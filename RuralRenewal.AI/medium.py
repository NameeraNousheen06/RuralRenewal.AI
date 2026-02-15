from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.camera import Camera
from kivy.core.camera import Camera as CoreCamera
import geocoder

# Register OpenCV as the camera backend (if available)
try:
    CoreCamera.register('opencv')
except Exception as e:
    print(f"Could not register OpenCV: {e}")

def send_email(subject, body, attachment_path):
    """Simulate sending an email and print a success message."""
    try:
        print("Simulating email sending...")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        print(f"Attachment: {attachment_path}")

        # Save the report as a text file
        report_filename = "report.txt"
        with open(report_filename, "w") as report_file:
            report_file.write(f"Subject: {subject}\n\n")
            report_file.write(body)
        print(f"Report saved as {report_filename}")

        return "Report sent successfully!"
    except Exception as e:
        return f"Error sending email: {str(e)}"

class ReportApp(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        # Camera widget
        self.camera = Camera(resolution=(640, 480), play=True)
        self.add_widget(self.camera)

        # Debug camera backend and status
        print(f"Camera backend: {self.camera._camera}")
        print(f"Camera resolution: {self.camera.resolution}")
        print(f"Camera playing: {self.camera.play}")

        # TextInput for entering the problem description
        self.description_input = TextInput(
            hint_text="Enter a description of the problem",
            multiline=True,
            size_hint=(1, 0.2)
        )
        self.add_widget(self.description_input)

        # Button to capture photo, save report, and send email
        self.capture_btn = Button(text="Capture, Save, and Send Report", size_hint=(1, 0.1))
        self.capture_btn.bind(on_press=self.capture_and_send)
        self.add_widget(self.capture_btn)

        # Label to display the status
        self.status_label = Label(text="Status will appear here.", size_hint=(1, 0.1))
        self.add_widget(self.status_label)

    def capture_and_send(self, instance):
        # Capture and save the image
        image_path = "captured_image.jpg"
        self.camera.export_to_png(image_path)
        print(f"Image captured and saved as {image_path}")

        # Get location
        location = geocoder.ip('me').latlng
        location_str = f"Latitude: {location[0]}, Longitude: {location[1]}" if location else "Location not available"
        print(f"Location: {location_str}")

        # Get problem description
        description = self.description_input.text.strip()
        if not description:
            self.status_label.text = "Please enter a description of the problem."
            return

        # Create the email body
        email_body = f"""
        Problem Description:
        {description}

        Location:
        {location_str}
        """

        # Simulate sending the email
        self.status_label.text = "Sending email..."
        result = send_email(
            subject="GHMC Report: Issue Found",
            body=email_body,
            attachment_path=image_path
        )
        self.status_label.text = result  # Display the result in the UI
        print(result)  # Print the result to the console

class AIReportingApp(App):
    def build(self):
        return ReportApp()

if __name__ == "__main__":
    AIReportingApp().run()
