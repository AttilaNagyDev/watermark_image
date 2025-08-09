from stat import UF_IMMUTABLE
from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Combobox
from PIL import Image, ImageDraw, ImageFont, ImageTk, ImageShow
ImageDraw.ImageDraw.font = ImageFont.truetype("Arial.ttf", 36)

UI_FONT = ("Arial", 14)
IMAGE_FILE = None
IMAGE_WIDTH = 0
IMAGE_HEIGHT = 0
RESIZED_WIDTH = 0
RESIZED_HEIGHT = 0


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

    # Declare these global variables for later use
    global IMAGE_WIDTH, IMAGE_HEIGHT, IMAGE_FILE, RESIZED_WIDTH, RESIZED_HEIGHT

    # Select an image file
    IMAGE_FILE = filedialog.askopenfilename(filetypes=(("JPG", "*.jpg"), ("JPEG", "*.jpeg"), ("PNG", "*.png")))

    # Open source image
    source_image = Image.open(IMAGE_FILE)

    # Get source image dimensions
    IMAGE_WIDTH, IMAGE_HEIGHT = source_image.size

    # Specify image orientation
    landscape = IMAGE_WIDTH > IMAGE_HEIGHT
    portrait = IMAGE_WIDTH < IMAGE_HEIGHT
    square = IMAGE_WIDTH == IMAGE_HEIGHT

    # Create Canvas
    canvas_width = 1140
    canvas_height = 690
    canvas = Canvas(app_window, width=canvas_width, height=canvas_height)


    if landscape:

        # If image is wider than the canvas, reopen image and scale it down
        if IMAGE_WIDTH > canvas_width:
            RESIZED_WIDTH = canvas_width
            RESIZED_HEIGHT = int((canvas_width / IMAGE_WIDTH) * IMAGE_HEIGHT)
            image = ImageTk.PhotoImage(Image.open(IMAGE_FILE).convert("RGBA")
                                       .resize(size=(RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)

    elif portrait:

        # If image is higher than the canvas, reopen image and scale it down
        if IMAGE_HEIGHT > canvas_height:
            RESIZED_HEIGHT = canvas_height
            RESIZED_WIDTH = int((canvas_height / IMAGE_HEIGHT) * IMAGE_WIDTH)
            image = ImageTk.PhotoImage(Image.open(IMAGE_FILE).convert("RGBA")
                                       .resize(size=(RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)

    elif square:

        # If image is larger than the canvas, reopen image and scale it down
        if IMAGE_HEIGHT > canvas_height:
            RESIZED_HEIGHT = canvas_height
            RESIZED_WIDTH = canvas_height
            image = ImageTk.PhotoImage(Image.open(IMAGE_FILE).convert("RGBA")
                                       .resize(size=(RESIZED_WIDTH, RESIZED_HEIGHT)))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)


def update_preview(image):
    """Update preview image with the watermark on it"""

    # Create Canvas
    canvas_width = 1140
    canvas_height = 690
    canvas = Canvas(app_window, width=canvas_width, height=canvas_height)

    with Image.open(image).convert("RGBA") as base_image:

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

        # Get watermark positon from the Combobox
        watermark_position = watermark_position_list.get()

        if watermark_position == "Top-Left":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text((100, 100), text=watermark_text, fill=color, align="left")

        elif watermark_position == "Top-Middle":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text(((IMAGE_WIDTH / 2), 40), text=watermark_text, fill=color, align="center")

        elif watermark_position == "Top-Right":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text(((IMAGE_WIDTH - 40), 40), text=watermark_text, fill=color, align="right")

        elif watermark_position == "Mid-Left":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text((40, (IMAGE_HEIGHT / 2)), text=watermark_text, fill=color, align="left")

        elif watermark_position == "Middle":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text(((IMAGE_WIDTH / 2), (IMAGE_HEIGHT / 2)), text=watermark_text, fill=color,
                            align="center")

        elif watermark_position == "Mid-Right":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text((IMAGE_WIDTH - 40, (IMAGE_HEIGHT / 2)), text=watermark_text, fill=color,
                            align="right")

        elif watermark_position == "Bottom-Left":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text((40, (IMAGE_HEIGHT - 40)), text=watermark_text, fill=color, align="left")

        elif watermark_position == "Bottom-Middle":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text(((IMAGE_WIDTH / 2), (IMAGE_HEIGHT - 40)), text=watermark_text, fill=color,
                            align="center")

        elif watermark_position == "Bottom-Right":
            drawn_text = ImageDraw.Draw(text)
            drawn_text.text(((IMAGE_WIDTH - 40), (IMAGE_HEIGHT - 40)), text=watermark_text, fill=color,
                            align="right")

        # Create watermarked image
        watermarked_image = ImageTk.PhotoImage(Image.alpha_composite(base_image, text).convert("RGBA")
                                               .resize(size=(RESIZED_WIDTH, RESIZED_HEIGHT)))
        canvas.image = watermarked_image
        canvas.place(x=5, y=35)
        canvas.create_image(canvas_width / 2, canvas_height / 2, image=watermarked_image)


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
watermark_text_label.place(x=291, y=2, anchor='s')
watermark_text_entry = Entry(bg="white", fg="black", font=UI_FONT, width=25)
watermark_text_entry.place(x=291, y=27, anchor='s')

# Watermark Text Color
watermark_text_color = Label(text="Watermark Text Color", font=UI_FONT)
watermark_text_color.place(x=503, y=2, anchor='s')
watermark_text_color_list = Combobox(app_window, values=("White", "Black", "Red", "Green", "Blue",), width=20)
watermark_text_color_list.place(x=503, y=26, anchor='s')

# Watermark Position
watermark_position_label = Label(text="Watermark Position", font=UI_FONT)
watermark_position_label.place(x=712, y=2, anchor='s')
watermark_position_list = Combobox(app_window, values=("Top-Left", "Top-Middle", "Top-Right",
                                                       "Mid-Left", "Middle", "Mid-Right",
                                                       "Bottom-Left", "Bottom-Middle", "Bottom-Right"),
                                   background="white", width=20)
watermark_position_list.place(x=712, y=26, anchor='s')

# Update Preview Button
update_preview_button = Button(text="Update Preview",
                               command=lambda: update_preview(image=IMAGE_FILE), font=UI_FONT)
update_preview_button.place(x=817, y=10, anchor='w', width=150)

# Save Image Button
save_image_button = Button(text="Save Image", command="", font=UI_FONT)
save_image_button.place(x=998, y=10, anchor='w', width=150)

app_window.mainloop()
