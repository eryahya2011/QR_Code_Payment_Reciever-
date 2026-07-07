import qrcode

#Taking UPI ID as input:
upi_id = input("Enter your UPI ID: ")

#upi://pay?pa=upi_id&pn=Name&mc=0000&tid=1234567890&tr=1234567890&tn=Payment%20for%20services&am=100.00&cu=INR

#Defining the UPI payment URL:

upi_url = f"upi://pay?pa={upi_id}&pn=Name&mc=0000&tid=1234567890&tr=1234567890&tn=Payment%20for%20services&am=100.00&cu=INR"

#Generating the QR code:
qr = qrcode.make(upi_url)

# Displaying the QR code:
qr.show()
