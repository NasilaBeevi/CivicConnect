import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:intl/intl.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ChatPage extends StatefulWidget {
  final String userId;
  final String userName;
  final String userPhotoUrl;

  const ChatPage({
    Key? key,
    required this.userId,
    required this.userName,
    required this.userPhotoUrl,
  }) : super(key: key);

  @override
  _ChatPageState createState() => _ChatPageState();
}

class _ChatPageState extends State<ChatPage> with SingleTickerProviderStateMixin {
  final TextEditingController _messageController = TextEditingController();
  final ScrollController _scrollController = ScrollController();
  final FocusNode _focusNode = FocusNode();
  List<Map<String, dynamic>> _messages = [];
  String? _userId;
  String? _baseUrl;
  String? _imgUrl;
  String? _lid;
  bool _isInitialLoading = true;
  bool _isSending = false;
  late AnimationController _animationController;
  late Animation<double> _fadeAnimation;

  // --- Theme Palette ---
  final Color emeraldGreen = const Color(0xFF064E3B);
  final Color softBeige = const Color(0xFFF5F5DC);
  final Color deepCharcoal = const Color(0xFF2D2D2D);

  @override
  void initState() {
    super.initState();
    _animationController = AnimationController(
      duration: const Duration(milliseconds: 800),
      vsync: this,
    );
    _fadeAnimation = CurvedAnimation(
      parent: _animationController,
      curve: Curves.easeOut,
    );
    _animationController.forward();

    _initializeSharedPreferences();

    Future.doWhile(() async {
      await Future.delayed(const Duration(seconds: 5));
      if (mounted) {
        await _fetchMessages(isInitial: false);
        return true;
      }
      return false;
    });
  }

  @override
  void dispose() {
    _messageController.dispose();
    _scrollController.dispose();
    _focusNode.dispose();
    _animationController.dispose();
    super.dispose();
  }

  // ---------------- LOGIC (UNCHANGED) ----------------
  Future<void> _initializeSharedPreferences() async {
    try {
      SharedPreferences sh = await SharedPreferences.getInstance();
      setState(() {
        _userId = sh.getString('lid') ?? '';
        _baseUrl = sh.getString('url') ?? '';
        _imgUrl = sh.getString('img_url') ?? '';
        _lid = sh.getString('lid') ?? '';
      });
      if (_userId!.isEmpty || _baseUrl!.isEmpty) {
        _showError('Failed to load user or server information.');
        return;
      }
      await _fetchMessages(isInitial: true);
    } catch (e) {
      _showError('Error initializing preferences: $e');
    }
  }

  Future<void> _fetchMessages({required bool isInitial}) async {
    if (_userId == null || _baseUrl == null || _lid == null) return;
    if (isInitial) setState(() => _isInitialLoading = true);

    try {
      final response = await http.post(
        Uri.parse('$_baseUrl/User_viewchat/'),
        body: {'from_id': _lid, 'to_id': widget.userId},
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        if (data['status'] == 'ok') {
          final newMessages = List<Map<String, dynamic>>.from(data['data']);
          if (!_areMessagesEqual(_messages, newMessages)) {
            setState(() => _messages = newMessages);
            WidgetsBinding.instance.addPostFrameCallback((_) {
              if (_scrollController.hasClients) {
                _scrollController.animateTo(
                  _scrollController.position.maxScrollExtent,
                  duration: const Duration(milliseconds: 300),
                  curve: Curves.easeOut,
                );
              }
            });
          }
        }
      }
    } catch (e) {
      debugPrint('Error fetching messages: $e');
    } finally {
      if (isInitial) setState(() => _isInitialLoading = false);
    }
  }

  bool _areMessagesEqual(List<Map<String, dynamic>> oldMessages, List<Map<String, dynamic>> newMessages) {
    if (oldMessages.length != newMessages.length) return false;
    for (int i = 0; i < oldMessages.length; i++) {
      if (oldMessages[i]['id'] != newMessages[i]['id'] || oldMessages[i]['msg'] != newMessages[i]['msg']) return false;
    }
    return true;
  }

  Future<void> _sendMessage() async {
    if (_messageController.text.trim().isEmpty || _userId == null || _baseUrl == null || _lid == null) return;
    setState(() => _isSending = true);

    try {
      final response = await http.post(
        Uri.parse('$_baseUrl/User_sendchat/'),
        body: {
          'from_id': _lid,
          'to_id': widget.userId,
          'message': _messageController.text.trim(),
        },
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        if (data['status'] == 'ok') {
          _messageController.clear();
          await _fetchMessages(isInitial: false);
        }
      }
    } catch (e) {
      _showError('Error sending message: $e');
    } finally {
      setState(() => _isSending = false);
    }
  }

  void _showError(String message) {
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(message), backgroundColor: emeraldGreen));
  }

  String _formatMessageTime(DateTime dateTime) {
    return DateFormat('MMM d, yyyy').format(dateTime);
  }

  // ---------------- UI ----------------
  @override
  Widget build(BuildContext context) {
    final userPhoto = widget.userPhotoUrl;

    return Scaffold(
      backgroundColor: softBeige,
      appBar: AppBar(
        backgroundColor: emeraldGreen,
        elevation: 0,
        foregroundColor: Colors.white,
        leading: IconButton(
          icon: const Icon(Icons.arrow_back_ios_new_rounded),
          onPressed: () => Navigator.pop(context),
        ),
        title: Row(
          children: [
            CircleAvatar(
              radius: 20,
              backgroundImage: NetworkImage(userPhoto),
              backgroundColor: Colors.white24,
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    widget.userName,
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                  ),
                  const Text(
                    'Emergency Response Team',
                    style: TextStyle(fontSize: 11, color: Colors.white70),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
      body: Column(
        children: [
          Expanded(
            child: _isInitialLoading
                ? Center(child: CircularProgressIndicator(color: emeraldGreen))
                : _messages.isEmpty
                ? const Center(child: Text('No messages yet. Start the conversation.'))
                : ListView.builder(
              controller: _scrollController,
              padding: const EdgeInsets.all(16),
              itemCount: _messages.length,
              itemBuilder: (context, index) {
                final message = _messages[index];
                final isSentByUser = message['from'].toString() == _userId;
                final messageDate = DateTime.parse(message['date']);

                return Column(
                  crossAxisAlignment: isSentByUser ? CrossAxisAlignment.end : CrossAxisAlignment.start,
                  children: [
                    Container(
                      margin: const EdgeInsets.only(bottom: 4, top: 8),
                      constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.75),
                      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                      decoration: BoxDecoration(
                        color: isSentByUser ? emeraldGreen : Colors.white,
                        borderRadius: BorderRadius.only(
                          topLeft: const Radius.circular(16),
                          topRight: const Radius.circular(16),
                          bottomLeft: Radius.circular(isSentByUser ? 16 : 4),
                          bottomRight: Radius.circular(isSentByUser ? 4 : 16),
                        ),
                        boxShadow: [
                          BoxShadow(
                            color: Colors.black.withOpacity(0.05),
                            blurRadius: 5,
                            offset: const Offset(0, 2),
                          )
                        ],
                      ),
                      child: Text(
                        message['msg'],
                        style: TextStyle(
                          color: isSentByUser ? Colors.white : deepCharcoal,
                          fontSize: 15,
                        ),
                      ),
                    ),
                    Text(
                      DateFormat('hh:mm a').format(messageDate),
                      style: const TextStyle(fontSize: 10, color: Colors.grey),
                    ),
                  ],
                );
              },
            ),
          ),

          // --- Input Area ---
          Container(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 30),
            decoration: const BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.only(topLeft: Radius.circular(30), topRight: Radius.circular(30)),
            ),
            child: Row(
              children: [
                Expanded(
                  child: Container(
                    padding: const EdgeInsets.symmetric(horizontal: 16),
                    decoration: BoxDecoration(
                      color: softBeige.withOpacity(0.5),
                      borderRadius: BorderRadius.circular(25),
                    ),
                    child: TextField(
                      controller: _messageController,
                      decoration: const InputDecoration(
                        hintText: 'Type your message...',
                        border: InputBorder.none,
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 12),
                GestureDetector(
                  onTap: _isSending ? null : _sendMessage,
                  child: Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: emeraldGreen,
                      shape: BoxShape.circle,
                    ),
                    child: _isSending
                        ? const SizedBox(width: 20, height: 20, child: CircularProgressIndicator(color: Colors.white, strokeWidth: 2))
                        : const Icon(Icons.send_rounded, color: Colors.white, size: 24),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}