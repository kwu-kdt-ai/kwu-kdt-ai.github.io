---
id: 9b98f1a411a4836c8f5781001afeb991
제목: '[화면] login_screen.dart'
상위_페이지_id: dfb8f1a411a482d090f38112db5313cd
순서: 650
형식: html
---

<pre><code class="language-dart"># login_screen.dart

import 'package:flutter/material.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:google_sign_in/google_sign_in.dart';
import '../theme.dart';
import '../services/auth_service.dart';
import 'main_screen.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State&lt;LoginScreen&gt; createState() =&gt; _LoginScreenState();
}

class _LoginScreenState extends State&lt;LoginScreen&gt; {
  bool _isSignup = false;
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  final _passwordConfirmController = TextEditingController();
  final _nameController = TextEditingController();
  bool _isLoading = false;
  String? _error;

  @override
  void dispose() {
    _emailController.dispose();
    _passwordController.dispose();
    _passwordConfirmController.dispose();
    _nameController.dispose();
    super.dispose();
  }

  void _goHome() {
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (_) =&gt; const MainScreen()),
    );
  }

  // 이메일 로그인 (서버 JWT)
  Future&lt;void&gt; _loginWithEmail() async {
    if (_emailController.text.isEmpty || _passwordController.text.isEmpty) {
      setState(() =&gt; _error = '이메일과 비밀번호를 입력하세요');
      return;
    }
    setState(() { _isLoading = true; _error = null; });
    try {
      await AuthService.login(
        email: _emailController.text.trim(),
        password: _passwordController.text,
      );
      if (mounted) _goHome();
    } catch (e) {
      if (mounted) setState(() =&gt; _error = e.toString().replaceFirst('Exception: ', ''));
    } finally {
      if (mounted) setState(() =&gt; _isLoading = false);
    }
  }

  // 회원가입
  Future&lt;void&gt; _signup() async {
    if (_nameController.text.isEmpty ||
        _emailController.text.isEmpty ||
        _passwordController.text.isEmpty) {
      setState(() =&gt; _error = '모든 항목을 입력하세요');
      return;
    }
    if (_passwordController.text != _passwordConfirmController.text) {
      setState(() =&gt; _error = '비밀번호가 일치하지 않습니다');
      return;
    }
    setState(() { _isLoading = true; _error = null; });
    try {
      await AuthService.signup(
          email: _emailController.text.trim(),
          password: _passwordController.text,
          name: _nameController.text.trim()
      );
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('회원가입 완료! 로그인해주세요')),
        );
        setState(() =&gt; _isSignup = false);
      }
    } catch (e) {
      if (mounted) setState(() =&gt; _error = e.toString().replaceFirst('Exception: ', ''));
    } finally {
      if (mounted) setState(() =&gt; _isLoading = false);
    }
  }

  // 구글 로그인 (Firebase → 서버 JWT)
  Future&lt;void&gt; _signInWithGoogle() async {
    setState(() { _isLoading = true; _error = null; });
    try {
      final googleUser = await GoogleSignIn.instance.authenticate();
      final idToken = googleUser.authentication.idToken;
      final credential = GoogleAuthProvider.credential(idToken: idToken);
      final userCred = await FirebaseAuth.instance.signInWithCredential(credential);
      final fbUser = userCred.user!;
      
      await AuthService.loginWithGoogle(
        email: fbUser.email ?? googleUser.email,
        name: fbUser.displayName ?? '구글 사용자',
        firebaseUid: fbUser.uid,
      );
      if (mounted) _goHome();
    } on GoogleSignInException catch (e) {
      if (e.code != GoogleSignInExceptionCode.canceled) {
        if (mounted) setState(() =&gt; _error = '구글 로그인 실패: ${e.code.name}');
      }
    } catch (e) {
      if (mounted) setState(() =&gt; _error = e.toString());
    } finally {
      if (mounted) setState(() =&gt; _isLoading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Row(
          children: [
            Icon(Icons.warning_amber_rounded, size: 20),
            SizedBox(width: 8),
            Text('졸음 가드', style: TextStyle(fontSize: 16)),
          ],
        ),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(
          children: [
            const SizedBox(height: 12),
            Container(
              decoration: BoxDecoration(
                border: Border.all(color: AppColors.cardBorder),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                children: [
                  Row(
                    children: [
                      _tab('로그인', !_isSignup, () =&gt; setState(() =&gt; _isSignup = false)),
                      _tab('회원가입', _isSignup, () =&gt; setState(() =&gt; _isSignup = true)),
                    ],
                  ),
                  Padding(
                    padding: const EdgeInsets.all(20),
                    child: _isSignup ? _signupForm() : _loginForm(),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _tab(String label, bool active, VoidCallback onTap) {
    return Expanded(
      child: InkWell(
        onTap: onTap,
        child: Container(
          padding: const EdgeInsets.symmetric(vertical: 14),
          decoration: BoxDecoration(
            border: Border(
              bottom: BorderSide(
                color: active ? AppColors.primary : AppColors.cardBorder,
                width: active ? 2 : 0.5,
              ),
            ),
          ),
          child: Text(
            label,
            textAlign: TextAlign.center,
            style: TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w500,
              color: active ? AppColors.primary : AppColors.textSecondary,
            ),
          ),
        ),
      ),
    );
  }

  Widget _loginForm() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _label('이메일'),
        TextField(
          controller: _emailController,
          keyboardType: TextInputType.emailAddress,
          decoration: const InputDecoration(hintText: '이메일을 입력하세요'),
        ),
        const SizedBox(height: 14),
        _label('비밀번호'),
        TextField(
          controller: _passwordController,
          obscureText: true,
          decoration: const InputDecoration(hintText: '비밀번호를 입력하세요'),
        ),
        const SizedBox(height: 18),
        if (_error != null) ...[
          Text(_error!, style: const TextStyle(color: AppColors.danger, fontSize: 13)),
          const SizedBox(height: 12),
        ],
        if (_isLoading)
          const Center(child: CircularProgressIndicator())
        else ...[
          ElevatedButton(onPressed: _loginWithEmail, child: const Text('로그인')),
          const SizedBox(height: 12),
          _divider(),
          const SizedBox(height: 12),
          _googleButton(),
        ],
      ],
    );
  }

  Widget _signupForm() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        _label('이름'),
        TextField(controller: _nameController,
            decoration: const InputDecoration(hintText: '이름을 입력하세요')),
        const SizedBox(height: 12),
        _label('이메일'),
        TextField(
          controller: _emailController,
          keyboardType: TextInputType.emailAddress,
          decoration: const InputDecoration(hintText: '이메일을 입력하세요'),
        ),
        const SizedBox(height: 12),
        _label('비밀번호'),
        TextField(
          controller: _passwordController,
          obscureText: true,
          decoration: const InputDecoration(hintText: '대소문자·숫자·특수문자 포함 8자리 이상'),
        ),
        const SizedBox(height: 12),
        _label('비밀번호 확인'),
        TextField(controller: _passwordConfirmController, obscureText: true,
            decoration: const InputDecoration(hintText: '다시 입력하세요')),
        const SizedBox(height: 18),
        if (_error != null) ...[
          Text(_error!, style: const TextStyle(color: AppColors.danger, fontSize: 13)),
          const SizedBox(height: 12),
        ],
        if (_isLoading)
          const Center(child: CircularProgressIndicator())
        else
          ElevatedButton(onPressed: _signup, child: const Text('회원가입')),
      ],
    );
  }

  Widget _label(String text) =&gt; Padding(
    padding: const EdgeInsets.only(bottom: 6),
    child: Text(text, style: const TextStyle(
      fontSize: 13, fontWeight: FontWeight.w500)),
  );

  Widget _divider() =&gt; Row(
    children: [
      const Expanded(child: Divider(color: AppColors.cardBorder)),
      Padding(
        padding: const EdgeInsets.symmetric(horizontal: 10),
        child: Text('또는', style: TextStyle(
          fontSize: 12, color: AppColors.textMuted)),
      ),
      const Expanded(child: Divider(color: AppColors.cardBorder)),
    ],
  );

  Widget _googleButton() =&gt; OutlinedButton.icon(
      onPressed: _signInWithGoogle,
      icon: const Text('G', style: TextStyle(
        fontSize: 16, fontWeight: FontWeight.bold, color: Color(0xFF4285F4))),
      label: const Text('Google로 계속하기'),
      style: OutlinedButton.styleFrom(
        minimumSize: const Size(double.infinity, 46),
        side: const BorderSide(color: AppColors.cardBorder),
        foregroundColor: AppColors.textPrimary,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
      ),
  );
}</code></pre>
