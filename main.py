from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Combobox
from PIL import Image, ImageDraw, ImageFont, ImageTk

UI_FONT = ("Arial", 14)
ERROR_MESSAGE = ("Arial", 20)
IMAGE_FILE = None
IMAGE_WIDTH = 0
IMAGE_HEIGHT = 0
RESIZED_WIDTH = 0
RESIZED_HEIGHT = 0
WATERMARKED_PIL_IMAGE = None
CANVAS_IMAGE = None
CANVAS_WIDTH = 1140
CANVAS_HEIGHT = 690


# ----------------------------------------------- CENTER WINDOW ON SCREEN ----------------------------------------------
def center_window(window, width, height):
    """Gets screen size and positions program window in the middle of the screen"""

    # Get screen Width and Height
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    # Calculate position X and Y coordinates
    x = (screen_width/2) - (width/2)
    y = (screen_height/2) - (height/2)

    # Set window size and its position
    window.geometry('%dx%d+%d+%d' % (width, height, x, y))


# -------------------------------------------------- IMAGE PROCESSING --------------------------------------------------
def open_image():
    """Opens image in app window in the canvas"""

    # Clear Canvas before placing the image
    canvas.delete(ALL)

    # If there was an error message, hide it
    if error_message:
        error_message.place_forget()

    # Import global variables
    global IMAGE_FILE, IMAGE_WIDTH, IMAGE_HEIGHT, RESIZED_WIDTH, RESIZED_HEIGHT, CANVAS_IMAGE

    # Select an image file
    IMAGE_FILE = filedialog.askopenfilename(filetypes=(("JPG", "*.jpg"), ("JPEG", "*.jpeg"), ("PNG", "*.png")))

    # Open source image
    source_image = Image.open(IMAGE_FILE)

    # Get source image dimensions
    IMAGE_WIDTH, IMAGE_HEIGHT = source_image.size

    # Only scale image if its width or height are larger than the canvas
    if IMAGE_WIDTH > CANVAS_WIDTH or IMAGE_HEIGHT > CANVAS_HEIGHT:

        # Determine side proportions for proper scaling
        width_proportion = CANVAS_WIDTH / IMAGE_WIDTH
        height_proportion = CANVAS_HEIGHT / IMAGE_HEIGHT

        # Scale down image to the canvas size
        if height_proportion < width_proportion:

            RESIZED_WIDTH = int(IMAGE_WIDTH * height_proportion)
            RESIZED_HEIGHT = CANVAS_HEIGHT

            CANVAS_IMAGE = ImageTk.PhotoImage(Image.open(IMAGE_FILE).convert("RGBA")
                                              .resize((RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = CANVAS_IMAGE
            canvas.create_image(CANVAS_WIDTH/2, (CANVAS_HEIGHT/2) + 5, image=CANVAS_IMAGE)

        elif width_proportion < height_proportion:

            RESIZED_WIDTH = CANVAS_WIDTH
            RESIZED_HEIGHT = int(IMAGE_HEIGHT * width_proportion)

            CANVAS_IMAGE = ImageTk.PhotoImage(Image.open(IMAGE_FILE).convert("RGBA")
                                              .resize((RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = CANVAS_IMAGE
            canvas.create_image(CANVAS_WIDTH/2, (CANVAS_HEIGHT/2) + 5, image=CANVAS_IMAGE)


def update_preview(image):
    """Update preview image with the watermark on it"""

    if image:

        # Reopen Image for editing
        with Image.open(image).convert("RGBA") as base_image:

            global WATERMARKED_PIL_IMAGE, CANVAS_IMAGE

            # Get the watermark text
            watermark_text = watermark_text_entry.get()

            # Get watermark text color
            watermark_color = watermark_text_color_list.get()

            # Determine text color
            color = ()
            if watermark_color == "White":
                color = (255, 255, 255, 200)
            elif watermark_color == "Black":
                color = (0, 0, 0, 200)
            elif watermark_color == "Red":
                color = (255, 0, 0, 200)
            elif watermark_color == "Green":
                color = (0, 255, 0, 200)
            elif watermark_color == "Blue":
                color = (0, 0, 255, 200)

            # Create coloured text layer
            text = Image.new("RGBA", size=base_image.size, color=(255, 255, 255, 0))

            # Get Font size and set globally
            font_size = int(watermark_text_size_list.get())
            ImageDraw.ImageDraw.font = ImageFont.truetype("Arial.ttf", font_size)

            # Get watermark positon from the Combobox
            watermark_position = watermark_position_list.get()

            # Place watermark to the required position
            if watermark_position == "Top-Left":
                drawn_text = ImageDraw.Draw(text)
                x = 10
                y = 10 - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Top-Middle":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                x = (IMAGE_WIDTH - text_width) / 2
                y = 10 - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Top-Right":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                x = IMAGE_WIDTH - text_width - 10
                y = 10 - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Mid-Left":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_height = bbox[3] - bbox[0]
                x = 10
                y = ((IMAGE_HEIGHT - text_height) / 2) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Middle":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[0]
                x = (IMAGE_WIDTH - text_width) / 2
                y = ((IMAGE_HEIGHT - text_height) / 2) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Mid-Right":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[0]
                x = IMAGE_WIDTH - text_width - 10
                y = ((IMAGE_HEIGHT - text_height) / 2) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Bottom-Left":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_height = bbox[3] - bbox[0]
                x = 10
                y = (IMAGE_HEIGHT - text_height - 10) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Bottom-Middle":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[0]
                x = (IMAGE_WIDTH - text_width) / 2
                y = (IMAGE_HEIGHT - text_height - 10) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            elif watermark_position == "Bottom-Right":
                drawn_text = ImageDraw.Draw(text)
                bbox = drawn_text.textbbox((0, 0), watermark_text, font=ImageFont.truetype("Arial.ttf", font_size))
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[0]
                x = IMAGE_WIDTH - text_width - 10
                y = (IMAGE_HEIGHT - text_height - 10) - 5
                drawn_text.text((x, y), text=watermark_text, fill=color)

            # Create watermarked PIL image
            WATERMARKED_PIL_IMAGE = Image.alpha_composite(base_image, text).convert("RGBA")

            # Display in canvas
            CANVAS_IMAGE = ImageTk.PhotoImage(WATERMARKED_PIL_IMAGE.resize(
                (RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = CANVAS_IMAGE
            canvas.create_image(CANVAS_WIDTH / 2, (CANVAS_HEIGHT / 2) + 5, image=CANVAS_IMAGE)

    else:

        # Display Error Message to user if there's no image opened
        error_message.place(x=600, y=50, anchor='center')



def save_image(image):

    # Ask user for the location to save and provide an initial file name
    file_to_save = filedialog.asksaveasfilename(filetypes=(("PNG Image", "*.png"),),
                                                initialfile="wm_image.png")

    if file_to_save:

        # Save image
        image.save(file_to_save, format="PNG")

        # Open image in default image viewer application
        Image.open(file_to_save).show()


# ------------------------------------------------------ UI SETUP ------------------------------------------------------
app_window = Tk()
app_window.title("Image Watermark")
app_window.config(padx=25, pady=35, width=1200, height=800)
app_window.resizable(width=False, height=False)
center_window(app_window, 1200, 800)

# Open Image Button
open_image_button = Button(text="Open Image", command=open_image, font=UI_FONT, takefocus=True)
open_image_button.place(x=5, y=10, anchor='w', width=150)


# Watermark Text Field
watermark_text_label = Label(text="Watermark text", font=UI_FONT)
watermark_text_label.place(x=310, y=2, anchor='s')
watermark_text_entry = Entry(bg="white", fg="black", font=UI_FONT, width=25)
watermark_text_entry.place(x=310, y=27, anchor='s')

# Show an initial value
watermark_text_entry.insert(0, "Your Watermark Text")


# Watermark Text Size
watermark_text_size = Label(text="Size", font=UI_FONT)
watermark_text_size.place(x=457, y=2, anchor='s')
watermark_text_size_list = Combobox(app_window, values=("10", "12", "14", "16", "18", "20",
                                                        "22", "24", "26", "28", "36", "48"), width=5)
watermark_text_size_list.place(x=457, y=26, anchor='s')

# Show an initial value
watermark_text_size_list.current(5)


# Watermark Text Color
watermark_text_color = Label(text="Watermark Text Color", font=UI_FONT)
watermark_text_color.place(x=578, y=2, anchor='s')
watermark_text_color_list = Combobox(app_window, values=("White", "Black", "Red", "Green", "Blue",), width=15)
watermark_text_color_list.place(x=578, y=26, anchor='s')

# Show an initial value
watermark_text_color_list.current(3)


# Watermark Position
watermark_position_label = Label(text="Watermark Position", font=UI_FONT)
watermark_position_label.place(x=732, y=2, anchor='s')
watermark_position_list = Combobox(app_window, values=("Top-Left", "Top-Middle", "Top-Right",
                                                       "Mid-Left", "Middle", "Mid-Right",
                                                       "Bottom-Left", "Bottom-Middle", "Bottom-Right"),
                                   background="white", width=12)
watermark_position_list.place(x=732, y=26, anchor='s')

# Show an initial value
watermark_position_list.current(8)


# Update Preview Button
update_preview_button = Button(text="Update Preview",
                               command=lambda: update_preview(image=IMAGE_FILE), font=UI_FONT)
update_preview_button.place(x=804, y=10, anchor='w', width=150)


# Save Image Button
save_image_button = Button(text="Save Image", command=lambda: save_image(image=WATERMARKED_PIL_IMAGE), font=UI_FONT)
save_image_button.place(x=998, y=10, anchor='w', width=150)


# Create Canvas
canvas = Canvas(app_window, width=CANVAS_WIDTH, height=CANVAS_HEIGHT + 5)
placeholder_img = PhotoImage(file="placeholder.png")
canvas.create_image(CANVAS_WIDTH / 2, (CANVAS_HEIGHT / 2) + 5, image=placeholder_img)
canvas.place(x=5, y=35)


# Error message
error_message = Label(text="Open an image first, then you can start working :)", font=ERROR_MESSAGE, fg='#E1253F')

app_window.mainloop()
