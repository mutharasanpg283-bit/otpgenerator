"""
OTP Verification System using Twilio Verify API
Modern GUI with proper error handling and Twilio Verify integration
"""

from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from tkinter import *
from tkinter import messagebox
import config


class OTPVerifier(Tk):
    """OTP verification application using Twilio Verify API"""
    
    def __init__(self):
        super().__init__()
        
        # Initialize Twilio client
        try:
            self.client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize Twilio: {str(e)}")
            self.destroy()
            return
        
        # Window configuration
        self.title("OTP Verification System - Twilio Verify")
        self.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        self.resizable(False, False)
        self.configure(bg=config.BG_COLOR)
        
        # Verification state variables
        self.verification_sid = None
        self.verified = False
        self.attempt_count = 0
        
        # Build UI
        self.create_ui()
        
        # Send initial verification
        self.send_verification()
    
    def send_verification(self):
        """Send verification code via Twilio Verify"""
        try:
            verification = self.client.verify.v2.services(
                config.TWILIO_VERIFY_SERVICE_SID
            ).verifications.create(
                to=config.RECIPIENT_PHONE_NUMBER,
                channel=config.VERIFY_CHANNEL,
                locale=config.VERIFY_LOCALE
            )
            
            self.verification_sid = verification.sid
            self.attempt_count = 0
            
            messagebox.showinfo(
                "Success",
                f"Verification code sent to {config.RECIPIENT_PHONE_NUMBER}\n"
                f"Channel: {config.VERIFY_CHANNEL.upper()}\n"
                f"Check your messages!"
            )
            self.status_label.config(
                text="✓ Verification sent via SMS",
                fg=config.SUCCESS_COLOR
            )
            
        except TwilioRestException as e:
            error_msg = f"Twilio Error: {e.msg}"
            messagebox.showerror("Send Failed", error_msg)
            self.status_label.config(text="✗ Failed to send verification", fg=config.ERROR_COLOR)
            
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {str(e)}")
            self.status_label.config(text="✗ Unexpected error", fg=config.ERROR_COLOR)
    
    def verify_code(self):
        """Verify the entered code against Twilio Verify"""
        if self.verified:
            messagebox.showinfo("Info", "Already verified successfully!")
            return
        
        if not self.verification_sid:
            messagebox.showerror("Error", "No verification in progress. Please resend.")
            return
        
        try:
            code = self.otp_entry.get().strip()
            
            if not code:
                messagebox.showwarning("Input Error", "Please enter the verification code")
                return
            
            if len(code) != 6:
                messagebox.showwarning("Input Error", "Verification code must be 6 digits")
                self.otp_entry.delete(0, END)
                return
            
            # Check the verification code
            verification_check = self.client.verify.v2.services(
                config.TWILIO_VERIFY_SERVICE_SID
            ).verification_checks.create(
                to=config.RECIPIENT_PHONE_NUMBER,
                code=code
            )
            
            if verification_check.status == "approved":
                messagebox.showinfo(
                    "Success",
                    "✓ Verification Approved!\nYou are now logged in."
                )
                self.verified = True
                self.status_label.config(
                    text="✓ Verification Approved!",
                    fg=config.SUCCESS_COLOR
                )
                self.otp_entry.config(state="disabled")
                
            else:
                self.attempt_count += 1
                remaining = config.MAX_ATTEMPTS - self.attempt_count
                
                if remaining > 0:
                    messagebox.showerror(
                        "Invalid Code",
                        f"The code is incorrect.\n{remaining} attempt(s) remaining."
                    )
                    self.status_label.config(
                        text=f"✗ Invalid code - {remaining} attempts left",
                        fg=config.ERROR_COLOR
                    )
                    self.otp_entry.delete(0, END)
                else:
                    messagebox.showerror(
                        "Failed",
                        "Maximum attempts exceeded.\nPlease request a new code."
                    )
                    self.status_label.config(
                        text="✗ Max attempts exceeded",
                        fg=config.ERROR_COLOR
                    )
                    self.otp_entry.config(state="disabled")
        
        except TwilioRestException as e:
            messagebox.showerror("Verification Error", f"Error: {e.msg}")
            self.status_label.config(text="✗ Verification check failed", fg=config.ERROR_COLOR)
            
        except ValueError:
            messagebox.showerror("Input Error", "Code must contain only numbers")
            self.otp_entry.delete(0, END)
            
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {str(e)}")
    
    def resend_code(self):
        """Request a new verification code"""
        if self.verified:
            messagebox.showinfo("Info", "Already verified. No need to resend.")
            return
        
        self.otp_entry.config(state="normal")
        self.otp_entry.delete(0, END)
        self.send_verification()
    
    def create_ui(self):
        """Create the user interface"""
        self.main_frame = Frame(self, bg=config.BG_COLOR)
        self.main_frame.pack(fill=BOTH, expand=True)
        
        # Canvas for background
        self.canvas = Canvas(
            self.main_frame,
            bg="white",
            width=config.CANVAS_WIDTH,
            height=config.CANVAS_HEIGHT,
            highlightthickness=0
        )
        self.canvas.place(x=100, y=60)
        
        # Title
        title_label = Label(
            self.canvas,
            text="OTP Verification",
            font=("Arial", 20, "bold"),
            bg="white",
            fg=config.PRIMARY_COLOR
        )
        title_label.place(x=60, y=15)
        
        # Instruction label
        instruction_label = Label(
            self.canvas,
            text="Enter the 6-digit code sent to your phone",
            font=("Arial", 11),
            bg="white",
            fg=config.TEXT_COLOR
        )
        instruction_label.place(x=15, y=60)
        
        # Code input label
        code_label = Label(
            self.canvas,
            text="Verification Code:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg=config.TEXT_COLOR
        )
        code_label.place(x=20, y=110)
        
        # Code entry field
        self.otp_entry = Entry(
            self.canvas,
            font=("Arial", 20),
            justify="center",
            borderwidth=2,
            relief="solid"
        )
        self.otp_entry.place(x=50, y=140, width=300, height=50)
        self.otp_entry.bind("<Return>", lambda event: self.verify_code())
        
        # Status label
        self.status_label = Label(
            self.canvas,
            text="Waiting for code entry...",
            font=("Arial", 9),
            bg="white",
            fg=config.WARNING_COLOR
        )
        self.status_label.place(x=20, y=230)
        
        # Button frame
        button_frame = Frame(self.main_frame, bg=config.BG_COLOR)
        button_frame.place(x=100, y=380, width=400, height=130)
        
        # Verify button
        verify_button = Button(
            button_frame,
            text="Verify Code",
            command=self.verify_code,
            font=("Arial", 12, "bold"),
            bg=config.PRIMARY_COLOR,
            fg="white",
            activebackground="#1976D2",
            cursor="hand2",
            border=0,
            padx=20,
            pady=10
        )
        verify_button.pack(pady=10, fill=X, padx=10)
        
        # Resend button
        resend_button = Button(
            button_frame,
            text="Resend Code",
            command=self.resend_code,
            font=("Arial", 12, "bold"),
            bg=config.SECONDARY_COLOR,
            fg="black",
            activebackground="#FFA000",
            cursor="hand2",
            border=0,
            padx=20,
            pady=10
        )
        resend_button.pack(pady=5, fill=X, padx=10)
        
        # Clear button
        clear_button = Button(
            button_frame,
            text="Clear",
            command=self.clear_entry,
            font=("Arial", 11),
            bg="#E0E0E0",
            fg=config.TEXT_COLOR,
            cursor="hand2",
            border=0,
            padx=20,
            pady=8
        )
        clear_button.pack(pady=5, fill=X, padx=10)
    
    def clear_entry(self):
        """Clear the code entry field"""
        self.otp_entry.delete(0, END)


def main():
    """Main entry point"""
    app = OTPVerifier()
    app.mainloop()


if __name__ == "__main__":
    main()
