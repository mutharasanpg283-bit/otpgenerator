# Twilio Verify OTP Configuration
# Using Twilio Verify API for better OTP management
# IMPORTANT: Keep this file secure and never commit to public repositories

# Twilio Account Credentials
TWILIO_ACCOUNT_SID = ''
TWILIO_AUTH_TOKEN = ''

# Twilio Verify Service SID
# Get this from: https://www.twilio.com/console/verify/services
TWILIO_VERIFY_SERVICE_SID = ''

# Recipient Phone Number (user's phone)
RECIPIENT_PHONE_NUMBER = ''

# Verify Configuration
VERIFY_CHANNEL = 'sms'  # 'sms' or 'call'
VERIFY_LOCALE = 'en'

# OTP Configuration
OTP_VALIDITY_SECONDS = 600  # 10 minutes (Verify default)
MAX_ATTEMPTS = 3

# UI Configuration
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 550
CANVAS_WIDTH = 400
CANVAS_HEIGHT = 280
PRIMARY_COLOR = "#2196F3"
SECONDARY_COLOR = "#FFC107"
SUCCESS_COLOR = "#4CAF50"
ERROR_COLOR = "#F44336"
WARNING_COLOR = "#FF9800"
TEXT_COLOR = "#333333"
BG_COLOR = "#F5F5F5"
