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
    """Opens image in app window"""
    # Select an image file
    image_file = filedialog.askopenfilename(filetypes=(("JPG", "*.jpg"), ("JPEG", "*.jpeg"), ("PNG", "*.png")))

    image = ImageTk.PhotoImage(Image.open(image_file).convert("RGBA").resize(size=(740, 466)))
    image_height = image.height()
    image_width = image.width()

    canvas = Canvas(app_window, width=740, height=466)

    if image_width > 740:
        resized_image = ImageTk.PhotoImage(Image.open(image_file).resize(size=(740, (int(image_width/740) * 466))))
        canvas.image = resized_image
    elif image_height > 466:
        resized_image = ImageTk.PhotoImage(Image.open(image_file).resize(size=((int(image_height/466) * 740), 466)))
        canvas.image = resized_image
    else:
        canvas.image = image

    canvas.place(x=5, y=35)
    canvas.create_image(370, 233, image=image)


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
app_window.config(padx=25, pady=35, width=800, height=600)
app_window.resizable(width=False, height=False)
center_window(app_window, 800, 600)

# Open Image Button
open_image_button = Button(text="Open Image", command=open_image, font=FONT, takefocus=True)
open_image_button.place(x=5, y=10, anchor='w', width=150)

# Watermark Text Field
watermark_text_label = Label(text="Watermark text", font=FONT)
watermark_text_label.place(x=270, y=2, anchor='s')
watermark_text_entry = Entry(bg="white", fg="black", font=FONT, width=25)
watermark_text_entry.place(x=270, y=27, anchor='s')

# Watermark Position
watermark_position_label = Label(text="Watermark Position", font=FONT)
watermark_position_label.place(x=484, y=2, anchor='s')
watermark_position_list = Combobox(app_window, values=("Top-Left", "Top-Middle", "Top-Right",
                                                       "Mid-Left", "Middle", "Mid-Right",
                                                       "Bottom-Left", "Bottom-Middle", "Bottom-Right"),
                                   background="white", width=20)
watermark_position_list.place(x=484, y=26, anchor='s')

# Preview Image Button
preview_image_button = Button(text="Preview Image", command="", font=FONT)
preview_image_button.place(x=596, y=10, anchor='w', width=150)

# # Image Frame
# image_frame = Frame(app_window, width=740, height=465, borderwidth=2, relief='sunken')
# image_frame.place(x=5, y=35)

# Save Image Button
save_image_button = Button(text="Save Image", command="", font=FONT)
save_image_button.place(x=5, y=525, anchor='w', width=740)


app_window.mainloop()
