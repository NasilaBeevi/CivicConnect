import 'dart:convert';
import 'package:civicconnect/ERT/home.dart';
import 'package:civicconnect/user/home.dart';
import 'package:civicconnect/user/registration.dart';
import 'package:flutter/material.dart';
import 'package:fluttertoast/fluttertoast.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class LoginPage extends StatefulWidget {
  const LoginPage({super.key});

  @override
  State<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends State<LoginPage> {
  final TextEditingController UsernameController = TextEditingController();
  final TextEditingController PasswordController = TextEditingController();

  // --- Consistent Theme Colors ---
  final Color emeraldGreen = const Color(0xFF064E3B);
  final Color softBeige = const Color(0xFFF5F5DC);
  final Color deepCharcoal = const Color(0xFF2D2D2D);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: softBeige,
      // AppBar styled to match other pages
      appBar: AppBar(
        elevation: 0,
        backgroundColor: emeraldGreen,
        foregroundColor: Colors.white,
        centerTitle: true,
        title: const Text(
          'CivicConnect',
          style: TextStyle(fontWeight: FontWeight.w800, letterSpacing: 1.2),
        ),
      ),
      body: SingleChildScrollView(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 30.0),
          child: Column(
            children: [
              const SizedBox(height: 50),
              // --- Welcome Header ---
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: emeraldGreen.withOpacity(0.1),
                  shape: BoxShape.circle,
                ),
                child: Icon(Icons.lock_person_rounded, size: 60, color: emeraldGreen),
              ),
              const SizedBox(height: 20),
              Text(
                "Welcome Back",
                style: TextStyle(
                  fontSize: 28,
                  fontWeight: FontWeight.w900,
                  color: deepCharcoal,
                ),
              ),
              const Text(
                "Login to your account to continue",
                style: TextStyle(color: Colors.grey, fontWeight: FontWeight.w500),
              ),
              const SizedBox(height: 40),

              // --- Username Field ---
              _buildTextField(
                controller: UsernameController,
                label: 'Username',
                icon: Icons.alternate_email_rounded,
              ),
              const SizedBox(height: 20),

              // --- Password Field ---
              _buildTextField(
                controller: PasswordController,
                label: 'Password',
                icon: Icons.lock_outline_rounded,
                isPassword: true,
              ),
              const SizedBox(height: 30),

              // --- Login Button ---
              SizedBox(
                width: double.infinity,
                height: 55,
                child: ElevatedButton(
                  onPressed: sendData,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: emeraldGreen,
                    foregroundColor: Colors.white,
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(15),
                    ),
                    elevation: 2,
                  ),
                  child: const Text(
                    'LOG IN',
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                ),
              ),

              const SizedBox(height: 20),

              // --- Signup Link ---
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Text("Don't have an account? "),
                  TextButton(
                    onPressed: () {
                      Navigator.push(
                        context,
                        MaterialPageRoute(builder: (context) => const Registration()),
                      );
                    },
                    child: Text(
                      'Sign Up',
                      style: TextStyle(
                        color: emeraldGreen,
                        fontWeight: FontWeight.bold,
                        decoration: TextDecoration.underline,
                      ),
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  // --- Styled Text Field Helper ---
  Widget _buildTextField({
    required TextEditingController controller,
    required String label,
    required IconData icon,
    bool isPassword = false,
  }) {
    return Container(
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(15),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: TextFormField(
        controller: controller,
        obscureText: isPassword,
        decoration: InputDecoration(
          labelText: label,
          labelStyle: const TextStyle(color: Colors.grey, fontSize: 14),
          prefixIcon: Icon(icon, color: emeraldGreen, size: 22),
          border: InputBorder.none,
          contentPadding: const EdgeInsets.symmetric(horizontal: 20, vertical: 15),
        ),
      ),
    );
  }

  // --- Logic remains unchanged ---
  Future<void> sendData() async {
    String username = UsernameController.text.trim();
    String password = PasswordController.text.trim();

    if (username.isEmpty || password.isEmpty) {
      Fluttertoast.showToast(msg: 'Fill all the fields');
      return;
    }

    final sh = await SharedPreferences.getInstance();
    String? url = sh.getString('url');

    if (url == null) {
      Fluttertoast.showToast(msg: 'Base URL not found');
      return;
    }

    final api = Uri.parse('${url}FlutterLogin/');

    try {
      final request = await http.post(api, body: {
        'username': username,
        'password': password,
      });

      if (request.statusCode == 200) {
        var data = jsonDecode(request.body);
        if (data['status'] == 'ok') {
          final sh = await SharedPreferences.getInstance();
          await sh.setString('lid', data['lid'].toString());

          if (data['type'] == "user") {
            Fluttertoast.showToast(msg: 'User login success');
            Navigator.pushReplacement(context, MaterialPageRoute(builder: (context) => const HomePage()));
          } else if (data['type'] == "ert") {
            Fluttertoast.showToast(msg: 'ERT login success');
            Navigator.pushReplacement(context, MaterialPageRoute(builder: (context) => const ERTHome()));
          } else {
            Fluttertoast.showToast(msg: 'No group assigned');
          }
        } else {
          Fluttertoast.showToast(msg: 'Invalid username or password');
        }
      } else {
        Fluttertoast.showToast(msg: 'Connection error');
      }
    } catch (e) {
      Fluttertoast.showToast(msg: 'Error: $e');
    }
  }
}