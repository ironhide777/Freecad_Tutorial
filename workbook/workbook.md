---
title: FreeCAD Tutorial
subtitle: A simple workbook for anyone who wants to learn CAD
---

![](images/cover.png){width=17cm}

**Contents**

- **Chapter 1: Getting Ready**
    - 1.1 Meet the Computer (1 hr)
    - 1.2 Installing FreeCAD (1 hr)
    - 1.3 Exploring the FreeCAD Screen (1 hr)
    - 1.4 Moving Around in 3D (1 hr)
- **Chapter 2: First Shapes**
    - 2.1 Creating Simple Objects (2 hr)
    - 2.2 Moving Objects (2 hr)
    - 2.3 Colours and Appearance (2 hr)
    - 2.4 Mini Project: Build a Toy Block Set (2 hr)
- **Chapter 3: Drawing Shapes (Sketcher)**
    - 3.1 What is a Sketch (2 hr)
    - 3.2 Drawing Basic Shapes (3 hr)
    - 3.3 Editing Shapes (3 hr)
    - 3.4 Mini Project: Draw a House (2 hr)
- **Chapter 4: From 2D to 3D**
    - 4.1 Making Shapes Pop Out (Extrude / Pad) (3 hr)
    - 4.2 Cutting Shapes (Pocket) (3 hr)
    - 4.3 Combining Shapes (3 hr)
    - 4.4 Mini Project: Make a Toy Brick (like LEGO) (3 hr)
- **Chapter 5: Fun Object Projects (12 Hours)**
    - 5.1 Build a Toy Car (3 hr)
    - 5.2 Build a Rocket (3 hr)
    - 5.3 Build a Cup (3 hr)
    - 5.4 Build a Simple Robot (3 hr)
- **Chapter 6: Creativity Time (8 Hours)**
    - 6.1 Make Your Own Toy (2 hr)
    - 6.2 Build a Simple Animal (2 hr)
    - 6.3 Build a Castle (2 hr)
    - 6.4 Color and Decorate Your Models (2 hr)
- **Chapter 7: Saving and Sharing (4 Hours)**
    - 7.1 Saving Projects (1 hr)
    - 7.2 Exporting Models (1 hr)
    - 7.3 Taking Pictures of Models (1 hr)
    - 7.4 Show Your Designs (1 hr)
- **Chapter 8: Challenge Projects (6 Hours)**
    - 8.1 Design Your Dream House (3 hr)
    - 8.2 Final Project: Build a Small Toy City (3 hr)

**How to use this workbook**

- Do one lesson at a time. Each lesson has a time next to it. Take longer if you need to; there is no hurry.
- Every step has a picture. Look at the picture, then do the same on your computer.
- If something goes wrong, press **Ctrl + Z** to undo. You cannot break anything.
- This workbook uses **FreeCAD 1.1.4**. Newer versions look almost the same.

# Chapter 1: Getting Ready

## 1.1 Meet the Computer (1 hr)

### What is a computer

A computer is a machine that follows instructions. You give it instructions with the **mouse** and the **keyboard**, and it shows you the result on the **screen**. FreeCAD is a program on the computer that lets you draw and build objects in 3D, like a digital workshop.

### The mouse: click, double-click, drag

![The three parts of a mouse](images/ch01_mouse_buttons.png){width=14cm}

1. **Click:** press the left button once and let go. This chooses (selects) something.
2. **Double-click:** press the left button twice, quickly. This opens something.
3. **Drag:** press the left button, keep holding it, move the mouse, then let go. This moves something.
4. **Right-click:** press the right button once. A small menu appears with choices.
5. **Wheel:** the small wheel between the buttons. Roll it to zoom in and out. You can also press it down like a button.

> **Tip:** Rest your hand on the mouse and let your wrist relax. Move slowly. If your hand shakes, click with the mouse resting on the table and do not lift it.

### Keyboard basics

![Keys you will use most](images/ch01_keyboard_basics.png){width=14cm}

1. **Ctrl + S** saves your work. Hold **Ctrl**, then press **S**, then let go of both.
2. **Ctrl + Z** undoes the last thing you did. Use it as often as you like.
3. **Delete** removes the object you have selected.
4. **Esc** (top-left corner of the keyboard) stops the tool you are using.
5. **Ctrl** held down while you click lets you select more than one object.

### Opening programs

![The FreeCAD icon](images/ch01_icon.png){width=3cm}

1. Look for this icon on your desktop, in the **Start** menu (Windows) or in **Applications** (Mac).
2. Double-click it to open FreeCAD.
3. If you cannot find it, install FreeCAD first (lesson 1.2).

**Practice:** open and close FreeCAD three times. To close it, click the **X** in the top-right corner of the window.

## 1.2 Installing FreeCAD (1 hr)

### Downloading FreeCAD from the official website

![The FreeCAD download page](images/ch01_download_page.png){width=16cm}

1. Open your internet browser (Chrome, Edge, Firefox or Safari).
2. Type **freecad.org/downloads.php** in the address bar and press **Enter**.
3. Find the box for your computer:
   - **Windows:** click **x86_64 installer**.
   - **Mac:** click **Apple Silicon** for newer Macs (M1, M2, M3 and later) or **Intel** for older Macs.
   - **Linux:** click **x86_64 AppImage**.
4. Wait for the download to finish. The file is large (about 700 MB), so it can take a few minutes.

> Only download FreeCAD from **freecad.org**. It is free. Never pay for it.

### Installing step by step

1. Open your **Downloads** folder and double-click the file you downloaded.
2. **Windows:** if Windows asks "Do you want to allow this app to make changes?", click **Yes**. Then click **Next** on each screen, and **Install**. When it finishes, click **Finish**.
3. **Mac:** drag the FreeCAD icon into the **Applications** folder.
4. **Linux:** right-click the AppImage, choose **Properties → Permissions**, tick **Allow executing file as program**, then double-click it.

### Opening FreeCAD

![The Welcome window you see the first time](images/ch01_welcome.png){width=16cm}

1. Double-click the FreeCAD icon.
2. The first time, a **Welcome to FreeCAD** window appears.
3. Leave **Language** as English (or choose yours).
4. Leave **Unit System** as **Standard (mm, kg, s, °)**. FreeCAD will measure in millimetres.
5. Leave **Navigation Style** as **CAD**. This workbook uses it.
6. Choose **FreeCAD Light** (easier to read) or **FreeCAD Dark**.
7. Click **Done**.

### First look at the interface

![The Start page](images/ch01_start_page.png){width=16cm}

1. You now see the **Start** page.
2. At the top, under **New File**, are buttons to start something new.
3. Under **Examples** are finished models made by others. Double-click one to look at it. Close it again with the **X** on its tab at the bottom.
4. Click **Empty File** to open a fresh, empty workspace.

![An empty document](images/ch01_empty_doc.png){width=16cm}

## 1.3 Exploring the FreeCAD Screen (1 hr)

![The parts of the FreeCAD screen](images/ch01_screen_labeled.png){width=16cm}

The screen has nine main parts. Find each one on your own screen.

### Menu bar

![The menu bar](images/ch01_menubar.png){width=12cm}

1. The words across the very top: **File, Edit, View, Tools, Macro, Windows, Help**.
2. Click **File**. You will see **New, Open, Save** and **Save As**. Click somewhere else to close the menu.
3. The menu bar changes slightly with the workbench you use.

### Toolbar

![Toolbars](images/ch01_toolbars.png){width=16cm}

1. The rows of small pictures (icons) under the menu bar.
2. Hold the mouse still over any icon for a moment. A small note appears telling you what it does.
3. The first icons are **New**, **Open** and **Save**. The curved arrows are **Undo** and **Redo**.

### 3D view

1. The big area in the middle. Your objects appear here.
2. The small coloured arrows in the bottom-right corner show the directions: **X** (red), **Y** (green), **Z** (blue, pointing up).

### Model tree and Property view

![Model tree (top) and Property view (bottom)](images/ch01_panels.png){width=5cm}

1. On the left, the **Model** tree lists every object in your file.
2. Click an object's name in the list, and it lights up in the 3D view.
3. Below the tree, the **Property view** shows the selected object's details, such as its size. You can change the numbers here.

![A selected object changes colour, and its details appear on the left](images/ch01_selected.png){width=16cm}

### Navigation cube

![The navigation cube](images/ch01_navcube.png){width=5cm}

1. The cube in the top-right corner of the 3D view.
2. Click a face of the cube (**TOP**, **FRONT**, **RIGHT**) to look at your model from that side.
3. Click the curved arrows to turn the view. Click the small cube below it for the 3D view.

### Workbenches

![The list of workbenches](images/ch01_workbench_list.png){width=6cm}

1. A workbench is a set of tools for one kind of job, like a toolbox.
2. Click the box at the top that shows a workbench name (for example **Part Design**). A list opens.
3. In this workbook you will use **Part** (simple shapes), **Sketcher** (2D drawing) and **Part Design** (building parts from drawings).
4. Choose **Part** now. Notice the toolbars change.

## 1.4 Moving Around in 3D (1 hr)

![The mouse in FreeCAD](images/ch01_mouse_freecad.png){width=14cm}

Let us make three shapes to practise with. Choose the **Part** workbench. Then click the **Cube**, **Cylinder** and **Sphere** icons (the first icons on the Part toolbar). The three shapes appear on top of each other. That is fine: in Chapter 2 you will learn to move them. In the pictures they have been moved apart so you can see each one.

### Rotate

![Looking from a different side](images/ch01_view_trimetric.png){width=12cm}

1. Put the mouse over the 3D view.
2. Press and hold the **wheel**, then also press and hold the **left button**.
3. Move the mouse slowly. The view turns.
4. Let go of both buttons.

> **Easier way:** if pressing two buttons is hard, use the **navigation cube** arrows, or the number keys in the next picture.

![Number keys change the view](images/ch01_view_keys.png){width=14cm}

### Zoom

![Zoomed in](images/ch01_zoom_in.png){width=12cm}

1. Put the mouse over the part you want to see bigger.
2. Roll the wheel **forward** to zoom in, **backward** to zoom out.
3. Lost your model? Press **V**, then **F**, to fit everything on the screen.

### Pan

1. Press and hold the **wheel** (do not roll it).
2. Move the mouse. The whole view slides left, right, up or down.
3. Let go.

### Practice with simple shapes

![Isometric view (key 0)](images/ch01_view_iso.png){width=8cm} ![Front view (key 1)](images/ch01_view_front.png){width=8cm}

![Top view (key 2)](images/ch01_view_top.png){width=8cm} ![Right view (key 3)](images/ch01_view_right.png){width=8cm}

1. Press **1**. You see the shapes from the front.
2. Press **2**. You see them from the top, like a bird.
3. Press **3**. You see them from the right side.
4. Press **0**. You are back to the 3D view.
5. Zoom in on the sphere, pan to the cube, then press **V, F**.
6. Save your file: press **Ctrl + S**, type the name **my-first-shapes**, click **Save**.

**Well done! You have finished Chapter 1.**

# Chapter 2: First Shapes

## 2.1 Creating Simple Objects (2 hr)

- Cube
- Sphere
- Cylinder
- Cone
- Changing size

## 2.2 Moving Objects (2 hr)

- Move
- Rotate
- Copy
- Delete

## 2.3 Colours and Appearance (2 hr)

- Change colour
- Transparency
- Hide and show objects

## 2.4 Mini Project: Build a Toy Block Set (2 hr)

# Chapter 3: Drawing Shapes (Sketcher)

## 3.1 What is a Sketch (2 hr)

- 2D drawing
- Grid and points
- Lines and circles

## 3.2 Drawing Basic Shapes (3 hr)

- Rectangle
- Triangle
- Circle
- Polygon

## 3.3 Editing Shapes (3 hr)

- Move points
- Change size
- Delete lines

## 3.4 Mini Project: Draw a House (2 hr)

# Chapter 4: From 2D to 3D

## 4.1 Making Shapes Pop Out (Extrude / Pad) (3 hr)

## 4.2 Cutting Shapes (Pocket) (3 hr)

## 4.3 Combining Shapes (3 hr)

- Add
- Cut
- Intersect

## 4.4 Mini Project: Make a Toy Brick (like LEGO) (3 hr)

# Chapter 5: Fun Object Projects (12 Hours)

## 5.1 Build a Toy Car (3 hr)

## 5.2 Build a Rocket (3 hr)

## 5.3 Build a Cup (3 hr)

## 5.4 Build a Simple Robot (3 hr)

# Chapter 6: Creativity Time (8 Hours)

## 6.1 Make Your Own Toy (2 hr)

## 6.2 Build a Simple Animal (2 hr)

## 6.3 Build a Castle (2 hr)

## 6.4 Color and Decorate Your Models (2 hr)

# Chapter 7: Saving and Sharing (4 Hours)

## 7.1 Saving Projects (1 hr)

- Save file
- Open file

## 7.2 Exporting Models (1 hr)

- STL export
- For 3D printing

## 7.3 Taking Pictures of Models (1 hr)

## 7.4 Show Your Designs (1 hr)

# Chapter 8: Challenge Projects (6 Hours)

## 8.1 Design Your Dream House (3 hr)

## 8.2 Final Project: Build a Small Toy City (3 hr)
