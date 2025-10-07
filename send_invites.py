import pandas as pd
import yagmail
import qrcode
from io import BytesIO

# ====== USER SETTINGS ======
YOUR_EMAIL = "ddc.cyber.paavai@gmail.com"  # Replace with your Gmail
YOUR_APP_PASSWORD = "wirl bwpa idhe uguj"  # App password
EXCEL_FILE = "participants.xlsx"  # Excel file name
IMAGE_FILE = "event_banner.jpg"   # Inline banner image
DIRECT_LINK = "https://hackshield-2k25.netlify.app/"  # Direct registration link

# ====== EMAIL SETTINGS ======
SUBJECT = "🔐 Invitation: Hands-on Workshop – HackShield 2K25"

MESSAGE_TEMPLATE = """\
<html>
  <body style="font-family: Arial, sans-serif; line-height:1.5; color:#1a1a1a; margin:0; padding:0;">
    <p style="font-size:16px;">
      Dear <b>{name}</b> from <b>{department}</b>, <b>{college}</b>, 👋<br>
      We’re delighted to invite a talented and enthusiastic learner like you to join us for our upcoming hands-on workshop — <b>HackShield 2K25</b>! Your participation will truly add value to this exciting learning experience.
    </p>

    <p style="margin-top:10px;">
      Greetings from the <b>Department of Cyber Security & MCA</b>, Paavai Engineering College!<br>
      The <b>Digital Defenders Club</b> is hosting a hands-on workshop designed to help you explore and strengthen key domains in cybersecurity and technology.
    </p>

    <p><img src="cid:event_banner.jpg" width="700" style="border-radius:10px; margin:10px 0;"></p>

    <p><b>Workshop Highlights:</b></p>
    <ul style="margin:0;">
      <li>Pentest Pro – Advanced Penetration Testing Techniques</li>
      <li>Linux Command Lab – Essential Linux Mastery</li>
      <li>Design Craft – Creative Design and Strategy</li>
      <li>Insights Pro – Deep Technical Analysis & Insights</li>
    </ul>

    <p style="margin-top:10px;">
      📅 <b>Date:</b> 11th October 2025<br>
      ⏰ <b>Time:</b> 09:30 AM<br>
      📍 <b>Venue:</b> Kalam’s Chamber<br>
      💻 <b>Note:</b> Laptops are mandatory (1 for every 2 participants)
    </p>

    <p style="margin-top:10px;">
      You can register instantly using the link below or by scanning the QR code:<br><br>
      🔗 <b>Register Now:</b> 
      <a href="{direct_link}" target="_blank" style="color:#0056b3; text-decoration:none;">{direct_link}</a><br><br>
      <img src="cid:qr_code.png" width="180" style="margin-top:5px;">
    </p>

    <p style="margin-top:10px;">
      We look forward to your enthusiastic participation and can’t wait to see you at <b>HackShield 2K25</b> — where learning meets innovation! 🚀
    </p>

    <p style="margin-top:10px;">
      Warm regards,<br>
      <b>Digital Defenders Club</b><br>
      Department of Cyber Security & MCA<br>
      Paavai Engineering College
    </p>
  </body>
</html>
"""

# ====== MAIN SCRIPT ======
data = pd.read_excel(EXCEL_FILE)
yag = yagmail.SMTP(YOUR_EMAIL, YOUR_APP_PASSWORD)

# Generate QR code for the direct link
qr = qrcode.QRCode(box_size=10, border=2)
qr.add_data(DIRECT_LINK)
qr.make(fit=True)
img_qr = qr.make_image(fill="black", back_color="white")
qr_bytes = BytesIO()
img_qr.save("qr_code.png", format='PNG')

# Loop through each participant
for _, row in data.iterrows():
    name = row["Participant Name"]
    email = row["Participant Email ID"]
    college = row["Participant College Name"]
    department = row["Participant Department"]

    html_message = MESSAGE_TEMPLATE.format(
        name=name,
        department=department,
        college=college,
        direct_link=DIRECT_LINK
    )

    yag.send(
        to=email,
        subject=SUBJECT,
        contents=[
            yagmail.inline(IMAGE_FILE),   # Inline banner image
            yagmail.inline("qr_code.png"),  # Inline QR code
            html_message
        ]
    )

    print(f"✅ Invitation sent to {name} ({email}) from {department}, {college}")

print("\n🎉 All HackShield 2K25 invitations sent successfully!")
