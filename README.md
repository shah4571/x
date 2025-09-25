# Raju_newbot - Telegram Session Generator & Account Management Bot

Raju_newbot হলো একটি fully automated Telegram bot, যা **Pyrogram** এবং **Telethon** ব্যবহার করে তৈরি করা হয়েছে। এটি ভেরিফাইড Telegram session তৈরি করে 2FA সহ, country-based pricing এবং auto balance update সহ admin reporting সমর্থন করে।  

---

## 🔹 Features

1. **OTP-Based Telegram Login**
   - ব্যবহারকারীরা তাদের ফোন নম্বর ইনপুট দেয়।
   - OTP Pyrogram ব্যবহার করে পাঠানো হয় এবং Telethon দিয়ে যাচাই করা হয়।
   - 2FA স্বয়ংক্রিয়ভাবে সক্রিয় হয় সেশনের সুরক্ষার জন্য।

2. **Automatic Balance Update**
   - Admin দেশ-ভিত্তিক দাম সেট করতে পারে।
   - ভেরিফিকেশন সফল হলে, ব্যবহারকারীর balance স্বয়ংক্রিয়ভাবে update হয়।
   - ব্যবহারকারী notification পায় number, price, এবং status সহ।

3. **Session Management**
   - Sessions export হয় **string sessions** হিসেবে।
   - Sessions পাঠানো হয় নির্দিষ্ট চ্যানেলগুলোতে: Submit, Verified, Rejected।
   - Multi-device এবং 2FA check করে invalid accounts reject করা হয়।

4. **Admin Channel Reports**
   - সমস্ত submitted, verified, এবং rejected accounts track করা হয়।
   - Real-time JSON reports generate হয়।

5. **Withdraw System**
   - Users balance withdraw করতে পারে **USDT (BEP20)**, **TRX**, বা **Bkash** এ।
   - Withdraw request admin channel এ report হয়।
   - Balance স্বয়ংক্রিয়ভাবে update হয় request submit করার পরে।

6. **Collapsible Menu**
   - ✅ /start
   - 🌐 /cap
   - 🎰 /account
   - 💸 /withdraw
   - 🆘 /support

---

## 🔹 Installation

1. Repository clone করুন:
```bash
git clone https://github.com/yourusername/Raju_newbot.git
cd Raju_newbot
