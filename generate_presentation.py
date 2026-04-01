from pptx import Presentation
from pptx.util import Inches

def create_presentation():
    # Create a presentation object
    prs = Presentation()

    # Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Line-Following Robot Project"
    subtitle.text = "An Overview of the Project"

    # Slide 1: Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Architecture"
    content.text = "The architecture consists of a microcontroller, sensors, motors, and a power supply. The microcontroller processes the input from the sensors to control the motors."  # Add more details if needed

    # Slide 2: Wiring
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Wiring"
    content.text = "An illustration of the wiring setup is shown in the image below. The sensors are connected to the microcontroller, and the motors are linked accordingly."
    # Add wiring image here

    # Slide 3: Code Structure
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Code Structure"
    content.text = "The code is structured into multiple modules: main control, sensor reading, motor control, and PID tuning. Each module is responsible for a specific aspect of the functionality."

    # Slide 4: PID Algorithm
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "PID Algorithm"
    content.text = "The PID controller calculates the control output based on the error value to minimize the difference between the desired position and the actual position."

    # Slide 5: Obstacle Handling
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Obstacle Handling"
    content.text = "The robot detects obstacles using ultrasonic sensors and employs specific strategies to navigate around them."

    # Slide 6: Stopping Strategy
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Stopping Strategy"
    content.text = "The robot implements a smooth stopping mechanism to prevent abrupt halts, utilizing feedback from the sensors."

    # Slide 7: Calibration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Calibration"
    content.text = "Regular calibration is required for sensors to ensure accurate readings and performance throughout the operation."

    # Slide 8: Tuning Guide
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Tuning Guide"
    content.text = "Tuning the PID parameters involves experimentation to achieve the desired response time and stability of the robot."

    # Slide 9: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = "Conclusion"
    content.text = "The line-following robot project provides valuable insights into robotics, programming, and control systems. It serves as a foundation for more advanced projects."

    # Save the presentation
    prs.save('line_following_robot_presentation.pptx')

create_presentation()