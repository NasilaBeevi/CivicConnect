
import 'package:flutter/material.dart';
import 'package:sensors_plus/sensors_plus.dart';
import 'package:geolocator/geolocator.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';
import 'dart:async';
import 'dart:math';



class DriverHomePage extends StatefulWidget {
  const DriverHomePage({super.key});

  @override
  State<DriverHomePage> createState() => _DriverHomePageState();
}

class _DriverHomePageState extends State<DriverHomePage> with SingleTickerProviderStateMixin {
  // Shake detection variables
  static const double shakeThreshold = 20;
  static const int shakeCooldownMs = 500;
  static const int consecutiveShakesRequired = 2;
  static const int shakeWindowMs = 1500;

  int _lastShakeTime = 0;
  int _consecutiveShakes = 0;
  bool _isShaking = false;

  // SOS variables
  bool _isSending = false;
  bool _showCountdown = false;
  int _countdown = 5;
  Timer? _countdownTimer;
  StreamSubscription<AccelerometerEvent>? _accelerometerSubscription;

  Position? _currentPosition;
  String _baseUrl = '';
  String _userId = '';
  bool _isDebugMode = true;

  @override
  void initState() {
    super.initState();
    _loadBaseUrl();
    _checkLocationPermission();
    _initializeShakeDetection();
  }

  Future<void> _loadBaseUrl() async {
    final sh = await SharedPreferences.getInstance();
    setState(() {
      _baseUrl = sh.getString('url') ?? '';
      _userId = sh.getString('lid') ?? '';
    });
  }

  Future<void> _checkLocationPermission() async {
    bool serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) {
      _showSnackBar('Please enable location services', Colors.orange);
      return;
    }

    LocationPermission permission = await Geolocator.checkPermission();
    if (permission == LocationPermission.denied) {
      permission = await Geolocator.requestPermission();
      if (permission == LocationPermission.denied) {
        _showSnackBar('Location permission denied', Colors.orange);
        return;
      }
    }

    if (permission == LocationPermission.deniedForever) {
      _showSnackBar('Location permissions permanently denied', Colors.red);
      return;
    }

    try {
      _currentPosition = await Geolocator.getCurrentPosition(
        desiredAccuracy: LocationAccuracy.high,
        timeLimit: const Duration(seconds: 10),
      );
      if (mounted) setState(() {});
    } catch (e) {
      _showSnackBar('Error getting location: $e', Colors.red);
    }
  }

  void _showSnackBar(String message, Color? color) {
    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(message),
          backgroundColor: color,
          behavior: SnackBarBehavior.floating,
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
        ),
      );
    }
  }

  void _initializeShakeDetection() {
    try {
      _accelerometerSubscription = accelerometerEvents.listen(
        _onAccelerometerEvent,
        onError: (error) {
          print('❌ ACCELEROMETER ERROR: $error');
          _showSnackBar('Accelerometer not available on this device', Colors.red);
        },
      );
      print('✅ Accelerometer initialized successfully');
    } catch (e) {
      print('❌ Failed to initialize accelerometer: $e');
      _showSnackBar('Shake detection not supported', Colors.red);
    }
  }
  void _onAccelerometerEvent(AccelerometerEvent event) {
    double magnitude = sqrt(event.x * event.x + event.y * event.y + event.z * event.z);
    double shakeForce = (magnitude - 9.81).abs();

    final now = DateTime.now().millisecondsSinceEpoch;

    // Raise thresholds for "shake"
    bool isShake = shakeForce > 30; // previously 20
    if (isShake && now - _lastShakeTime > shakeCooldownMs) {
      _consecutiveShakes++;
      _lastShakeTime = now;

      if (_consecutiveShakes >= consecutiveShakesRequired && !_isSending && !_showCountdown) {
        _consecutiveShakes = 0;
        _triggerSOS();
      }
    } else if (now - _lastShakeTime > shakeWindowMs) {
      _consecutiveShakes = 0;
    }
  }


  void _triggerSOS() {
    setState(() {
      _showCountdown = true;
      _countdown = 5;
    });

    _countdownTimer?.cancel();
    _countdownTimer = Timer.periodic(const Duration(seconds: 1), (timer) {
      if (_countdown <= 1) {
        timer.cancel();
        _sendSOS();
      } else {
        if (mounted) {
          setState(() => _countdown--);
        }
      }
    });

    if (mounted) {
      showDialog(
        context: context,
        barrierDismissible: false,
        builder: (context) => AlertDialog(
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
          backgroundColor: Colors.white,
          title: Row(
            children: [
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: Colors.red.shade50,
                  borderRadius: BorderRadius.circular(10),
                ),
                child: const Icon(Icons.warning_amber_rounded, color: Colors.red, size: 28),
              ),
              const SizedBox(width: 12),
              const Expanded(
                child: Text(
                  'Emergency Alert',
                  style: TextStyle(
                    color: Colors.red,
                    fontWeight: FontWeight.bold,
                    fontSize: 20,
                  ),
                ),
              ),
            ],
          ),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: Colors.red.shade50,
                  shape: BoxShape.circle,
                ),
                child: const Icon(
                  Icons.phone_in_talk,
                  size: 48,
                  color: Colors.red,
                ),
              ),
              const SizedBox(height: 16),
              const Text(
                'Shake detected!\nSending emergency alert in:',
                textAlign: TextAlign.center,
                style: TextStyle(fontSize: 16, height: 1.5),
              ),
              const SizedBox(height: 20),
              Container(
                width: 80,
                height: 80,
                decoration: BoxDecoration(
                  color: Colors.red,
                  shape: BoxShape.circle,
                  boxShadow: [
                    BoxShadow(
                      color: Colors.red.withOpacity(0.4),
                      blurRadius: 20,
                      spreadRadius: 5,
                    ),
                  ],
                ),
                child: Center(
                  child: Text(
                    '$_countdown',
                    style: const TextStyle(
                      fontSize: 40,
                      fontWeight: FontWeight.bold,
                      color: Colors.white,
                    ),
                  ),
                ),
              ),
              const SizedBox(height: 24),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: () {
                    _cancelSOS();
                    Navigator.pop(context);
                  },
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.grey.shade200,
                    foregroundColor: Colors.black87,
                    padding: const EdgeInsets.symmetric(vertical: 14),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                    elevation: 0,
                  ),
                  child: const Text(
                    'Cancel',
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.w600),
                  ),
                ),
              ),
            ],
          ),
        ),
      );
    }
  }

  void _cancelSOS() {
    _countdownTimer?.cancel();
    if (mounted) {
      setState(() {
        _showCountdown = false;
        _countdown = 5;
        _consecutiveShakes = 0;
      });
    }
  }

  Future<void> _sendSOS() async {
    if (Navigator.canPop(context)) {
      Navigator.pop(context);
    }

    if (mounted) {
      setState(() {
        _isSending = true;
        _showCountdown = false;
      });
    }

    try {
      await _checkLocationPermission();

      if (_currentPosition == null) {
        throw Exception('Unable to get current location');
      }

      if (_baseUrl.isEmpty || _userId.isEmpty) {
        throw Exception('Server configuration missing');
      }

      final response = await http.post(
        Uri.parse('$_baseUrl/myapp/send_sos/'),
        headers: {'Content-Type': 'application/x-www-form-urlencoded'},
        body: {
          'latitude': _currentPosition!.latitude.toString(),
          'longitude': _currentPosition!.longitude.toString(),
          'user_id': _userId,
        },
      ).timeout(const Duration(seconds: 10));

      if (response.statusCode == 200) {
        _showSnackBar(
          '🚨 SOS SENT SUCCESSFULLY!\nEmergency services notified',
          Colors.green,
        );
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } catch (e) {
      _showSnackBar('Failed to send SOS: $e', Colors.red);
    } finally {
      if (mounted) {
        setState(() {
          _isSending = false;
          _countdown = 5;
        });
      }
    }
  }

  @override
  void dispose() {
    _accelerometerSubscription?.cancel();
    _countdownTimer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: SafeArea(
        child: Column(
          children: [
            // Header with wave design
            Stack(
              children: [
                Container(
                  height: 200,
                  decoration: const BoxDecoration(
                    gradient: LinearGradient(
                      begin: Alignment.topLeft,
                      end: Alignment.bottomRight,
                      colors: [
                        Color(0xFF1E3A8A),
                        Color(0xFF3B82F6),
                      ],
                    ),
                  ),
                ),
                Positioned(
                  bottom: 0,
                  left: 0,
                  right: 0,
                  child: CustomPaint(
                    size: Size(MediaQuery.of(context).size.width, 60),
                    painter: WavePainter(),
                  ),
                ),


                Positioned(
                  top: 40,
                  left: 24,
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Hi Welcome',
                        style: TextStyle(
                          fontSize: 16,
                          color: Colors.white.withOpacity(0.9),
                        ),
                      ),
                      const SizedBox(height: 4),
                      const Text(
                        'Driver Dashboard',
                        style: TextStyle(
                          fontSize: 28,
                          fontWeight: FontWeight.bold,
                          color: Colors.white,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),

            // Content
            Expanded(
              child: SingleChildScrollView(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const SizedBox(height: 8),

                    // Grid of feature cards
                    GridView.count(
                      shrinkWrap: true,
                      physics: const NeverScrollableScrollPhysics(),
                      crossAxisCount: 2,
                      mainAxisSpacing: 16,
                      crossAxisSpacing: 16,
                      childAspectRatio: 0.85,
                      // children: [
                      //   _buildFeatureCard(
                      //     title: 'Nearby\nHospitals',
                      //     icon: Icons.local_hospital,
                      //     color: const Color(0xFF2196F3),
                      //     onTap: () => Navigator.push(
                      //       context,
                      //       MaterialPageRoute(
                      //         builder: (context) => const DriverNearbyHospitalsPage(),
                      //       ),
                      //     ),
                      //   ),
                      //   _buildFeatureCard(
                      //     title: 'Report\nIssue',
                      //     icon: Icons.report_problem,
                      //     color: const Color(0xFF4CAF50),
                      //     onTap: () => Navigator.push(
                      //       context,
                      //       MaterialPageRoute(
                      //         builder: (context) => const SendComplaints(),
                      //       ),
                      //     ),
                      //   ),
                      //
                      //
                      // ],
                    ),

                    const SizedBox(height: 24),

                    // Status indicators
                    if (_isSending || _showCountdown) ...[
                      Container(
                        padding: const EdgeInsets.all(16),
                        decoration: BoxDecoration(
                          color: _isSending ? Colors.red.shade50 : Colors.orange.shade50,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(
                            color: _isSending ? Colors.red.shade200 : Colors.orange.shade200,
                            width: 2,
                          ),
                        ),
                        child: Row(
                          children: [
                            if (_isSending)
                              const SizedBox(
                                height: 24,
                                width: 24,
                                child: CircularProgressIndicator(
                                  color: Colors.red,
                                  strokeWidth: 2.5,
                                ),
                              )
                            else
                              Icon(
                                Icons.timer,
                                color: Colors.orange.shade700,
                                size: 24,
                              ),
                            const SizedBox(width: 12),
                            Expanded(
                              child: Text(
                                _isSending
                                    ? 'Sending Emergency SOS...'
                                    : 'SOS in $_countdown seconds...',
                                style: TextStyle(
                                  fontSize: 16,
                                  fontWeight: FontWeight.w600,
                                  color: _isSending ? Colors.red.shade800 : Colors.orange.shade800,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildFeatureCard({
    required String title,
    required IconData icon,
    required Color color,
    required VoidCallback onTap,
  }) {
    return Material(
      color: Colors.white,
      borderRadius: BorderRadius.circular(20),
      elevation: 3,
      shadowColor: color.withOpacity(0.3),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(20),
        child: Container(
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: Colors.grey.shade200),
          ),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: color.withOpacity(0.1),
                  shape: BoxShape.circle,
                ),
                child: Icon(
                  icon,
                  size: 40,
                  color: color,
                ),
              ),
              const SizedBox(height: 12),
              Text(
                title,
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.bold,
                  color: Colors.grey.shade800,
                  height: 1.3,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class WavePainter extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()
      ..color = Colors.white
      ..style = PaintingStyle.fill;

    final path = Path()
      ..moveTo(0, size.height * 0.5)
      ..quadraticBezierTo(
        size.width * 0.25,
        size.height * 0.1,
        size.width * 0.5,
        size.height * 0.5,
      )
      ..quadraticBezierTo(
        size.width * 0.75,
        size.height * 0.9,
        size.width,
        size.height * 0.5,
      )
      ..lineTo(size.width, size.height)
      ..lineTo(0, size.height)
      ..close();

    canvas.drawPath(path, paint);
  }

  @override
  bool shouldRepaint(CustomPainter oldDelegate) => false;
}