# QR_Code_Payment_Reciever-
A simple Python project that generates a UPI payment QR code from a user-provided UPI ID. The QR code can be scanned using apps like Google Pay or PhonePe to initiate payments. Built using the qrcode library, it demonstrates basic QR generation and UPI integration.



# 💳 UPI QR Code Generator (Python)

A simple Python project that generates a **UPI payment QR code** using a provided UPI ID. This QR can be scanned using any UPI-supported mobile application (Google Pay, PhonePe, Paytm, etc.) to initiate a payment.

---

## 📌 Features

* Generate QR code instantly from a UPI ID
* Predefined payment details (amount, note, transaction ID, etc.)
* Works offline after setup
* Minimal and beginner-friendly code

---

## ⚙️ How It Works

The script constructs a **UPI payment URL** using the standard UPI format:

```
upi://pay?pa=<UPI_ID>&pn=<Name>&mc=<MerchantCode>&tid=<TransactionID>&tr=<ReferenceID>&tn=<Note>&am=<Amount>&cu=INR
```

This URL is then converted into a QR code using the `qrcode` Python library.

---

## 🛠️ Requirements

* Python 3.x
* `qrcode` library

Install the required library using:

```bash
pip install qrcode[pil]
```

---

## ▶️ Usage

1. Run the script:

```bash
python your_script_name.py
```

2. Enter your UPI ID when prompted:

```
Enter your UPI ID: example@upi
```

3. A QR code will be generated and displayed automatically.

---

## 🧾 Example

Input:

```
example@upi
```

Output:

* A scannable QR code containing payment details:

  * Amount: ₹100.00
  * Note: Payment for services

---

## 📂 Project Structure

```
upi-qr-generator/
│
├── main.py
└── README.md
```

---

## ⚠️ Notes

* Replace static fields like:

  * `Name`
  * `Amount`
  * `Transaction ID`
* For real-world applications, generate **dynamic transaction IDs**.
* Ensure correctness of UPI ID before sharing QR.

---

## 🚀 Future Improvements

* Add GUI (Tkinter / PyQt)
* Allow dynamic input for amount and name
* Save QR code as image file
* Add validation for UPI ID

---

## 📜 License

This project is open-source and free to use for educational purposes.

---

## 👨‍💻 Author

Developed as a beginner Python project to understand QR code generation and UPI payment integration.

---
