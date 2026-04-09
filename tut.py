import qrcode
qr=qrcode.make("https://www.codechef.com/")
qr.save("My_qrcode.png")
print("Qr code generated sucessfully")