import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'login.dart';

void main() {
  runApp(const myapp());
}

class myapp extends StatelessWidget {
  const myapp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(fontFamily: 'sans-serif'),
      home: const ip_page(),
    );
  }
}

class ip_page extends StatefulWidget {
  const ip_page({super.key});

  @override
  State<ip_page> createState() => _ip_pageState();
}

class _ip_pageState extends State<ip_page> {
  // Keeping your default IP logic
  TextEditingController ipController = TextEditingController(text: "192.168.29.20");

  // --- Consistent Theme Colors ---
  final Color emeraldGreen = const Color(0xFF064E3B);
  final Color softBeige = const Color(0xFFF5F5DC);
  final Color deepCharcoal = const Color(0xFF2D2D2D);
  final Color ksebYellow = const Color(0xFFFFB300);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: softBeige,
      appBar: AppBar(
        elevation: 0,
        backgroundColor: emeraldGreen,
        foregroundColor: Colors.white,
        centerTitle: true,
        title: const Text(
          "CivicConnect",
          style: TextStyle(fontWeight: FontWeight.w800, letterSpacing: 1.2),
        ),
      ),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.symmetric(horizontal: 30),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                // --- Decorative Server Icon ---
                Container(
                  padding: const EdgeInsets.all(25),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    shape: BoxShape.circle,
                    boxShadow: [
                      BoxShadow(
                        color: Colors.black.withOpacity(0.05),
                        blurRadius: 20,
                        offset: const Offset(0, 10),
                      )
                    ],
                  ),
                  child: Icon(Icons.lan_outlined, size: 60, color: emeraldGreen),
                ),
                const SizedBox(height: 30),

                Text(
                  "Server Configuration",
                  style: TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.w900,
                    color: deepCharcoal,
                  ),
                ),
                const SizedBox(height: 10),
                const Text(
                  "Enter the local IP address of your Django server to establish a connection.",
                  textAlign: TextAlign.center,
                  style: TextStyle(color: Colors.grey, fontSize: 13),
                ),
                const SizedBox(height: 40),

                // --- IP Address Input ---
                Container(
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(15),
                    boxShadow: [
                      BoxShadow(
                        color: Colors.black.withOpacity(0.03),
                        blurRadius: 10,
                        offset: const Offset(0, 4),
                      ),
                    ],
                  ),
                  child: TextField(
                    controller: ipController,
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontWeight: FontWeight.bold,
                      letterSpacing: 2,
                      color: emeraldGreen,
                    ),
                    decoration: InputDecoration(
                      labelText: "IP Address",
                      labelStyle: const TextStyle(letterSpacing: 0, color: Colors.grey),
                      hintText: "e.g. 192.168.1.1",
                      prefixIcon: Icon(Icons.settings_ethernet, color: emeraldGreen),
                      border: InputBorder.none,
                      contentPadding: const EdgeInsets.symmetric(vertical: 20),
                    ),
                  ),
                ),

                const SizedBox(height: 30),

                // --- Connect Button ---
                SizedBox(
                  width: double.infinity,
                  height: 60,
                  child: ElevatedButton(
                    onPressed: () async {
                      String ip = ipController.text.toString();
                      final sh = await SharedPreferences.getInstance();

                      // Keeping your exact path logic
                      sh.setString("url", "http://" + ip + ":8000/myapp/");
                      sh.setString("imgurl", "http://" + ip + ":8000");

                      Navigator.push(
                          context,
                          MaterialPageRoute(builder: (context) => const LoginPage())
                      );
                    },
                    style: ElevatedButton.styleFrom(
                      backgroundColor: ksebYellow, // Matches your accent color
                      foregroundColor: deepCharcoal,
                      elevation: 0,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(15),
                      ),
                    ),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: const [
                        Text(
                          "ESTABLISH CONNECTION",
                          style: TextStyle(fontWeight: FontWeight.w900, letterSpacing: 1),
                        ),
                        SizedBox(width: 10),
                        Icon(Icons.key_rounded, size: 20),
                      ],
                    ),
                  ),
                ),

                const SizedBox(height: 20),
                Text(
                  "Default Port: 8000",
                  style: TextStyle(
                    color: emeraldGreen.withOpacity(0.5),
                    fontSize: 12,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}