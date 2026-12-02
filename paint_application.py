
import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk


PEACH_BG = "#FFE8D6"
PEACH_PANEL = "#FFD7BA"
PEACH_BUTTON = "#FFBE98"
PEACH_HOVER = "#FFA877"
TEXT_COLOR = "#5C3D2E"
FONT_MAIN = ("Arial", 10, "bold")


CANVAS_WIDTH = 900
CANVAS_HEIGHT = 400

root = tk.Tk()
root.title("My Paint Application")
root.geometry("1000x620")
root.configure(bg=PEACH_BG)

canvas_frame = tk.Frame(root, bg=PEACH_BUTTON, padx=4, pady=4)
canvas_frame.pack(padx=20, pady=15)

canvas = tk.Canvas(canvas_frame, width=CANVAS_WIDTH,
                   height=CANVAS_HEIGHT, bg="white",
                   cursor="cross", highlightthickness=0)
canvas.pack()


image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
draw = ImageDraw.Draw(image)
canvas_image = None


current_color = "black"
brush_size = 5
tool = "brush"
start_x = start_y = None
last_x = last_y = None
preview_shape = None

history = []


def choose_color():
    """Open the color chooser and update the drawing color."""
    global current_color, tool
    selected = colorchooser.askcolor(title="Choose a color")
    if selected[1] is not None:
        current_color = selected[1]
        tool = "brush"
        color_button.config(bg=current_color)

def set_color(color):
    global current_color, tool

    current_color = color
    tool = "brush"
    color_button.config(bg=current_color)


def set_tool(selected_tool):
    """Change the active drawing tool."""
    global tool
    tool = selected_tool


def change_brush_size(value):
    """Update the brush size using the slider."""
    global brush_size
    brush_size = int(float(value))


def start_drawing(event):
    """Remember the mouse position and save the previous drawing."""
    global last_x, last_y, start_x, start_y

    history.append(image.copy())

    last_x, last_y = event.x, event.y
    start_x, start_y = event.x, event.y


def draw_motion(event):
    """Draw while the left mouse button is held."""
    global last_x, last_y

    color = "white" if tool == "eraser" else current_color

    if tool in ("brush", "eraser"):

        canvas.create_line(last_x, last_y, event.x, event.y,
                           fill=color, width=brush_size,
                           capstyle=tk.ROUND, smooth=True)

        # Draw on the Pillow image for saving.
        draw.line((last_x, last_y, event.x, event.y),
                  fill=color, width=brush_size)

        radius = brush_size / 2

        draw.ellipse(
            (event.x - radius, event.y - radius,
             event.x + radius, event.y + radius),
            fill=color
        )

        last_x, last_y = event.x, event.y

    else:
        preview_shape_drawing(event)



def preview_shape_drawing(event):
    """Show a temporary shape while the mouse is dragged."""
    global preview_shape

    if preview_shape is not None:
        canvas.delete(preview_shape)

    if tool == "line":
        preview_shape = canvas.create_line(
            start_x, start_y, event.x, event.y,
            fill=current_color, width=brush_size)

    elif tool == "rectangle":
        preview_shape = canvas.create_rectangle(
            start_x, start_y, event.x, event.y,
            outline=current_color, width=brush_size)

    elif tool == "oval":
        preview_shape = canvas.create_oval(
            start_x, start_y, event.x, event.y,
            outline=current_color, width=brush_size)

    elif tool == "triangle":
        left = min(start_x, event.x)
        right = max(start_x, event.x)
        top = min(start_y, event.y)
        bottom = max(start_y, event.y)

        points = [
            ((left + right) // 2, top),
            (left, bottom),
            (right, bottom)
        ]

        preview_shape = canvas.create_polygon(
            points,
            outline=current_color,
            fill="",
            width=brush_size
        )

    elif tool == "filled_rectangle":
        preview_shape = canvas.create_rectangle(
        start_x, start_y, event.x, event.y,
        fill=current_color, outline=current_color,
        width=brush_size)

    elif tool == "filled_oval":
        preview_shape = canvas.create_oval(
        start_x, start_y, event.x, event.y,
        fill=current_color, outline=current_color,
        width=brush_size)

    

def finish_drawing(event):
    """Store the selected shape in the Pillow image."""
    global preview_shape

    if tool == "line":
        draw.line((start_x, start_y, event.x, event.y),
                  fill=current_color, width=brush_size)

    elif tool == "rectangle":
        draw.rectangle((start_x, start_y, event.x, event.y),
                       outline=current_color, width=brush_size)

    elif tool == "oval":
        draw.ellipse((start_x, start_y, event.x, event.y),
                     outline=current_color, width=brush_size)

    elif tool == "triangle":
        left = min(start_x, event.x)
        right = max(start_x, event.x)
        top = min(start_y, event.y)
        bottom = max(start_y, event.y)

        points = [
            ((left + right) // 2, top),
            (left, bottom),
            (right, bottom)
        ]

        draw.polygon(
            points,
            outline=current_color,
            width=brush_size
        )

    elif tool == "filled_rectangle":
        draw.rectangle((start_x, start_y, event.x, event.y),
                       fill=current_color, outline=current_color,
                       width=brush_size)

    elif tool == "filled_oval":
        draw.ellipse((start_x, start_y, event.x, event.y),
                     fill=current_color, outline=current_color,
                     width=brush_size)

    if tool in ("line", "rectangle", "oval", "triangle"
                "filled_rectangle", "filled_oval"):
        preview_shape = None
        refresh_canvas()


def undo():
    """Remove the most recent drawing action."""
    global image, draw

    if history:
        image = history.pop()
        draw = ImageDraw.Draw(image)
        refresh_canvas()


def refresh_canvas():
    """Display the current Pillow image on the Tkinter canvas."""
    global canvas_image
    canvas.delete("all")
    canvas_image = ImageTk.PhotoImage(image)
    canvas.create_image(0, 0, anchor="nw", image=canvas_image)


def clear_canvas():
    global image, draw, preview_shape

    answer = messagebox.askyesno(
        "Clear Canvas",
        "Are you sure you want to clear the canvas?"
    )

    if answer:
        history.clear()
        image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
        draw = ImageDraw.Draw(image)
        preview_shape = None
        refresh_canvas()



def open_image():
    """Open an image and display it on the canvas."""
    global image, draw

    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")])

    if file_path:
        try:
            opened_image = Image.open(file_path).convert("RGB")
            opened_image = opened_image.resize((CANVAS_WIDTH, CANVAS_HEIGHT))
            image = opened_image
            draw = ImageDraw.Draw(image)
            history.clear()
            refresh_canvas()

        except Exception as error:
            messagebox.showerror("Error", f"Could not open image:\n{error}")


def save_image():
    """Save the current drawing as an image file."""
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png"),
                   ("JPEG Image", "*.jpg"),
                   ("Bitmap Image", "*.bmp")])

    if file_path:
        try:
            image.save(file_path)
            messagebox.showinfo("Saved", "Your drawing has been saved!")

        except Exception as error:
            messagebox.showerror("Error", f"Could not save image:\n{error}")



def make_button(parent, text, command):
    """Create one peach button so we do not repeat the styling."""
    return tk.Button(parent, text=text, command=command,
                     bg=PEACH_BUTTON, fg=TEXT_COLOR,
                     activebackground=PEACH_HOVER,
                     activeforeground=TEXT_COLOR,
                     font=FONT_MAIN, relief="flat", padx=10, pady=4,
                     cursor="hand2")


# MAIN TOOLBAR
toolbar = tk.Frame(root, bg=PEACH_PANEL, padx=10, pady=8)
toolbar.pack(pady=5, padx=20, fill="x")


# ROW 1: COLORS
color_row = tk.Frame(toolbar, bg=PEACH_PANEL)
color_row.pack(pady=3)

color_button = make_button(color_row, "Choose Color", choose_color)
color_button.pack(side="left", padx=2)

make_button(color_row, "Black",
            lambda: set_color("black")).pack(side="left", padx=2)

make_button(color_row, "Red",
            lambda: set_color("red")).pack(side="left", padx=2)

make_button(color_row, "Blue",
            lambda: set_color("blue")).pack(side="left", padx=2)

make_button(color_row, "Green",
            lambda: set_color("green")).pack(side="left", padx=2)

make_button(color_row, "Yellow",
            lambda: set_color("yellow")).pack(side="left", padx=2)

make_button(color_row, "Purple",
            lambda: set_color("purple")).pack(side="left", padx=2)


# ROW 2: DRAWING TOOLS
tool_row = tk.Frame(toolbar, bg=PEACH_PANEL)
tool_row.pack(pady=3)

make_button(tool_row, "Brush",
            lambda: set_tool("brush")).pack(side="left", padx=2)

make_button(tool_row, "Eraser",
            lambda: set_tool("eraser")).pack(side="left", padx=2)

make_button(tool_row, "Line",
            lambda: set_tool("line")).pack(side="left", padx=2)

make_button(tool_row, "Rectangle",
            lambda: set_tool("rectangle")).pack(side="left", padx=2)

make_button(tool_row, "Oval",
            lambda: set_tool("oval")).pack(side="left", padx=2)

make_button(tool_row, "Triangle",
            lambda: set_tool("triangle")).pack(side="left", padx=2)

make_button(tool_row, "Filled Rectangle",
            lambda: set_tool("filled_rectangle")).pack(side="left", padx=2)

make_button(tool_row, "Filled Oval",
            lambda: set_tool("filled_oval")).pack(side="left", padx=2)


# ROW 3: SETTINGS AND ACTIONS
action_row = tk.Frame(toolbar, bg=PEACH_PANEL)
action_row.pack(pady=3)

tk.Label(action_row, text="Brush Size:",
         bg=PEACH_PANEL, fg=TEXT_COLOR,
         font=FONT_MAIN).pack(side="left", padx=3)

size_slider = tk.Scale(
    action_row,
    from_=1,
    to=100,
    orient="horizontal",
    command=change_brush_size,
    length=150,
    bg=PEACH_PANEL,
    fg=TEXT_COLOR,
    troughcolor=PEACH_BUTTON,
    highlightthickness=0
)

size_slider.set(5)
size_slider.pack(side="left", padx=5)

make_button(action_row, "Undo", undo).pack(side="left", padx=3)
make_button(action_row, "Clear", clear_canvas).pack(side="left", padx=3)
make_button(action_row, "Open", open_image).pack(side="left", padx=3)
make_button(action_row, "Save", save_image).pack(side="left", padx=3)


canvas.bind("<Button-1>", start_drawing)
canvas.bind("<B1-Motion>", draw_motion)
canvas.bind("<ButtonRelease-1>", finish_drawing)


root.mainloop()
