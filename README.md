Painting Application

Name: John Micko R. Dela Vega



Project Description

A simple drawing application built using Python, Tkinter, and Pillow. It allows users to create drawings using different tools, customize colors and brush sizes, and draw various shapes such as lines, rectangles, ovals, and triangles. It also includes features like filled shapes, undo, clear canvas, open image, and save image.



REQUIREMENTS COMPLETED

1. I improved my Paint Application by increasing the brush size range from 1–30 to 1–100, allowing users to draw thicker lines and make bigger brush strokes. I also modified the draw\_motion() function to make the saved brush strokes have rounded ends, making their appearance closer to what is displayed on the canvas. These improvements make the Paint Application more flexible and help maintain a consistent appearance between the drawing canvas and the saved image.
2. I added an Undo feature to my Paint Application by creating a drawing history using a Python list. Before every drawing action, the program saves a copy of the current image using image.copy(). When the Undo button is clicked, the program retrieves the previous image from the history using history.pop() and displays it again on the canvas. This allows users to undo their most recent brush strokes, eraser strokes, and shapes without clearing their entire drawing.
3. I added two new drawing tools to my Paint Application: Filled Rectangle and Filled Oval. I modified the shape preview and drawing functions to use the fill property, allowing the inside of the shapes to be filled with the currently selected color. I also added two buttons to the toolbar so users can easily select these tools. The filled shapes are also saved in the image and can be removed using the Undo feature.
4. I added a Triangle tool to my Paint Application by using the create\_polygon() function in Tkinter to display a triangle preview while dragging the mouse. I also used Pillow's draw.polygon() function to save the finished triangle in the image. I added a Triangle button to the toolbar so users can easily select the new drawing tool. The feature also supports the existing Undo function.
5. I used messagebox.askyesno() to display a confirmation dialog before clearing the canvas. If the user clicks Yes, the canvas is cleared. If the user clicks No, nothing changes and the existing drawing remains. I also add if function so when the user click either of these two, the clear function will be done.
6. I added six quick-color buttons: Black, Red, Blue, Green, Yellow, and Purple. I created a set\_color() function to change the current drawing color whenever a button is clicked. Each button uses a lambda function to pass its assigned color to set\_color(). This makes it easier for users to choose a drawing color with just one click instead of opening the color picker every time.

I also noticed that after adding several new buttons, the toolbar became too crowded and no longer fit on the screen, so I tried adjusting its layout to make everything fit properly. First, I adjusted the application window size using root.geometry("1000x620"). This controls the overall width and height of the program. I also adjusted CANVAS\_WIDTH to 900 and CANVAS\_HEIGHT to 400 to make the drawing area fit properly while leaving enough space for the toolbar. Next, I organized the toolbar by dividing it into three separate rows using tk.Frame(). The first row contains the color selection buttons, the second row contains the drawing tools, and the third row contains the brush-size slider and action buttons such as Undo, Clear, Open, and Save. I used .pack() to position each row vertically and side="left" to arrange the buttons horizontally within each row. I also added padding using padx and pady to provide proper spacing between the buttons. Overall, I adjusted the window and canvas dimensions and organized the toolbar into separate rows to make the application look more organized and ensure that all buttons and controls fit properly on the screen.

