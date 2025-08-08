from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Combobox
from PIL import Image, ImageDraw, ImageFont, ImageTk, ImageShow

GREY = "#5C6672"
FONT = ("Arial", 14)
BOLD_FONT = ("Arial", 14, "bold")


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

    # Select an image file
    image_file = filedialog.askopenfilename(filetypes=(("JPG", "*.jpg"), ("JPEG", "*.jpeg"), ("PNG", "*.png")))

    # Open source image
    source_image = Image.open(image_file)

    # Get source image dimensions
    image_width, image_height = source_image.size

    # Specify image orientation
    landscape = image_width > image_height
    portrait = image_width < image_height
    square = image_width == image_height

    # Create Canvas
    canvas_width = 1140
    canvas_height = 690
    canvas = Canvas(app_window, width=canvas_width, height=canvas_height)


    if landscape:

        # If image is wider than the canvas, reopen image and scale it down
        if image_width > canvas_width:
            resized_width = canvas_width
            resized_height = (canvas_width / image_width) * image_height
            image = ImageTk.PhotoImage(Image.open(image_file).convert("RGBA")
                                       .resize(size=(resized_width, int(resized_height))))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)

    elif portrait:

        # If image is higher than the canvas, reopen image and scale it down
        if image_height > canvas_height:
            resized_height = canvas_height
            resized_width = (canvas_height / image_height) * image_width
            image = ImageTk.PhotoImage(Image.open(image_file).convert("RGBA")
                                       .resize(size=(int(resized_width), resized_height)))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)

    elif square:

        # If image is larger than the canvas, reopen image and scale it down
        if image_height > canvas_height:
            resized_height = canvas_height
            resized_width = canvas_height
            image = ImageTk.PhotoImage(Image.open(image_file).convert("RGBA")
                                       .resize(size=(resized_width, resized_height)))
            canvas.image = image
            canvas.place(x=5, y=35)
            canvas.create_image(canvas_width / 2, canvas_height / 2, image=image)


def place_watermark():
    """Place watermark on the image"""

    # Get the watermark text
    watermark_text = watermark_text_entry.get()

    # Get the positon from the Combobox
    watermark_position = watermark_position_list.get()

    if watermark_position == "Top-Left":
        pass
    elif watermark_position == "Top-Middle":
        pass
    elif watermark_position == "Top-Right":
        pass
    elif watermark_position == "Mid-Left":
        pass
    elif watermark_position == "Middle":
        pass
    elif watermark_position == "Mid-Right":
        pass
    elif watermark_position == "Bottom-Left":
        pass
    elif watermark_position == "Bottom-Middle":
        pass
    elif watermark_position == "Bottom-Right":
        pass



# ------------------------------------------------------ UI SETUP ------------------------------------------------------
app_window = Tk()
app_window.title("Image Watermark")
app_window.config(padx=25, pady=35, width=1200, height=800)
app_window.resizable(width=False, height=False)
center_window(app_window, 1200, 800)

# Open Image Button
open_image_button = Button(text="Open Image", command=open_image, font=FONT, takefocus=True)
open_image_button.place(x=5, y=10, anchor='w', width=150)

# Watermark Text Field
watermark_text_label = Label(text="Watermark text", font=FONT)
watermark_text_label.place(x=295, y=2, anchor='s')
watermark_text_entry = Entry(bg="white", fg="black", font=FONT, width=25)
watermark_text_entry.place(x=295, y=27, anchor='s')

# Watermark Position
watermark_position_label = Label(text="Watermark Position", font=FONT)
watermark_position_label.place(x=505, y=2, anchor='s')
watermark_position_list = Combobox(app_window, values=("Top-Left", "Top-Middle", "Top-Right",
                                                       "Mid-Left", "Middle", "Mid-Right",
                                                       "Bottom-Left", "Bottom-Middle", "Bottom-Right"),
                                   background="white", width=20)
watermark_position_list.place(x=505, y=26, anchor='s')

# Watermark Text Color
watermark_text_color = Label(text="Watermark Text Color", font=FONT)
watermark_text_color.place(x=710, y=2, anchor='s')
watermark_text_color_list = Combobox(app_window, values=("White", "Black", "Red", "Green", "Blue",), width=20)
watermark_text_color_list.place(x=710, y=26, anchor='s')

# Update Preview Button
update_preview_button = Button(text="Update Preview", command="", font=FONT)
update_preview_button.place(x=813, y=10, anchor='w', width=150)

# Save Image Button
save_image_button = Button(text="Save Image", command="", font=FONT)
save_image_button.place(x=998, y=10, anchor='w', width=150)


app_window.mainloop()
