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

In this chapter you will make solid shapes, like wooden toy blocks. You will learn to make them, move them, turn them, copy them and paint them.

We use the **Part** workbench. Before each lesson:

1. Open FreeCAD.
2. On the Start page, click **Empty File**.
3. In the workbench box at the top, choose **Part**.

## 2.1 Creating Simple Objects (2 hr)

![The four shape buttons on the Part toolbar](images/ch02_part_toolbar.png){width=12cm}

A **solid** is a shape you could hold in your hand, like a block or a ball. The Part workbench has a button for each simple solid. The first four buttons on the second row of icons are **Cube**, **Cylinder**, **Sphere** and **Cone**.

> **Tip:** Hold the mouse still over a button for a moment. A small note shows its name. You can also find all four shapes in the menu **Part → Primitives**.

### Cube

![Click Cube (red circle). A cube appears in the 3D view and in the Model tree](images/ch02_cube.png){width=16cm}

A **cube** is a box with six square sides, like a dice.

1. Click the **Cube** button (the blue box, the first button on the Part toolbar).
2. A cube appears in the 3D view. Its corner sits at the centre point of the world.
3. Look at the **Model** tree on the left. A new line called **Cube** has appeared.
4. Each side of the new cube is **10 mm** long.

> **Tip:** Lost your cube? Press **V**, then **F** (View Fit) to see everything.

### Sphere

![Click Sphere. A ball appears](images/ch02_sphere.png){width=16cm}

A **sphere** is a round ball.

1. Click the **Sphere** button (the round blue ball, third button).
2. A ball appears. Its centre is at the centre point of the world, so it sits partly inside the cube. That is fine. You will learn to move it in lesson 2.2.
3. The new ball has a **Radius** of **5 mm**. The radius is the distance from the middle of the ball to its outside.

In the pictures in this chapter the shapes have been moved apart so you can see each one clearly.

### Cylinder

![Click Cylinder. A tube-shaped solid appears](images/ch02_cylinder.png){width=16cm}

A **cylinder** is round like a tin can.

1. Click the **Cylinder** button (second button).
2. A thin cylinder appears, standing up straight.
3. It has a **Radius** of **2 mm** and a **Height** of **10 mm**.

### Cone

![Click Cone. A cone appears](images/ch02_cone.png){width=16cm}

A **cone** is like an ice-cream cone or a party hat.

1. Click the **Cone** button (fourth button, a pointed shape).
2. A cone appears. Look closely: it is wider at the top than at the bottom, like an upside-down cup.
3. A cone has two sizes: **Radius1** (the bottom circle) and **Radius2** (the top circle). The new cone has Radius1 = **2 mm** and Radius2 = **4 mm**, and a **Height** of **10 mm**.
4. To make a pointed cone, set **Radius2** to **0**. You will learn how in the next section.

![All four shapes, moved apart: cube, sphere, cylinder and cone](images/ch02_four_shapes.png){width=12cm}

### Changing size

![The size numbers of a box are in the Property view, on the Data tab](images/ch02_size_props.png){width=7cm}

Every shape keeps its size as numbers. You can change the numbers at any time.

1. Click the shape's name in the **Model** tree (for example **Cube**). It turns green in the 3D view.
2. Look at the **Property view** under the tree. Make sure the **Data** tab at the bottom is chosen.
3. For a cube, find **Length**, **Width** and **Height** (in the red box in the picture).
4. Double-click the number next to **Length**. It turns into a box you can type in.
5. Type **40** and press **Enter**. The cube becomes 40 mm long.
6. Change **Height** to **10** the same way. The cube becomes a flat bar.

![The cube is now 40 mm long and 10 mm high](images/ch02_size.png){width=16cm}

Other shapes have their own numbers:

- **Sphere:** **Radius**.
- **Cylinder:** **Radius** and **Height**.
- **Cone:** **Radius1**, **Radius2** and **Height**.

> **Tip:** Typing a number is easier and more exact than dragging. If you type a wrong number, press **Ctrl + Z** to undo.

**Practice:** make a cube that is 20 × 20 × 20 mm, a ball with radius 10, a cylinder with radius 8 and height 25, and a pointed cone with Radius1 = 10, Radius2 = 0 and Height = 20.

## 2.2 Moving Objects (2 hr)

![The Placement property, opened up. Position x, y and z move the shape](images/ch02_placement_props.png){width=7cm}

New shapes always appear at the centre of the world, on top of each other. To put a shape somewhere else, change its **Placement**. Placement means *where the shape is* and *which way it is turned*.

Remember the three directions from Chapter 1: **x** goes to the right (red), **y** goes away from you (green), **z** goes up (blue).

### Move

1. Click the shape in the **Model** tree.
2. In the **Property view** (**Data** tab), find **Placement**. Click the small arrow (**▸**) in front of it. More lines open.
3. Click the small arrow in front of **Position**. You now see **x**, **y** and **z**.
4. Double-click the number next to **z**, type **20** and press **Enter**.
5. The shape moves 20 mm up.

![The cube has moved 20 mm up (z = 20)](images/ch02_moved_up.png){width=16cm}

> **Tip:** Set **x** to move right (or a minus number to move left). Set **y** to move back (or a minus number to move forward). Set **z** to move up.

**The Placement window (an easier way)**

![Edit → Placement opens this panel on the right](images/ch02_placement_panel.png){width=8cm}

1. Click the shape in the Model tree.
2. Click the menu **Edit → Placement...**
3. A **Placement** panel opens on the right side of the screen.
4. Under **Translation**, type the numbers for **X**, **Y** and **Z**.
5. Click **OK**.

### Rotate

![The cube turned by 30 degrees around the up (Z) direction](images/ch02_rotated.png){width=16cm}

To rotate means to turn.

1. Click the shape in the Model tree.
2. Click **Edit → Placement...**
3. Under **Rotation**, look at **Axis**. The three numbers say which direction to turn around. **0, 0, 1** means "turn around the up (Z) direction", like a spinning top. Leave it like that.
4. Next to **Angle**, type **30** and press **Enter**.
5. Click **OK**. The shape turns by 30 degrees.

> **Tip:** A full turn is 360 degrees. A quarter turn is 90 degrees.

**Moving with the mouse (Transform)**

![Edit → Transform shows arrows you can drag](images/ch02_transform.png){width=16cm}

1. Click the shape in the Model tree.
2. Click **Edit → Transform**.
3. Coloured arrows and curved lines appear at the corner of the shape. Drag an **arrow** (marked **U**, **V** or **W**) to slide the shape in that direction. Drag a round **dot** on a curved line to turn the shape.
4. Click **OK** in the panel on the right when you are happy.

> **Tip:** If your hand shakes, use **Edit → Placement** and type numbers instead. It is easier and exact.

### Copy

![The Edit menu: Copy, Duplicate Selection, Delete, Placement and Transform](images/ch02_edit_menu.png){width=7cm}

1. Click the shape you want to copy in the Model tree.
2. Click **Edit → Duplicate Selection**.
3. A copy appears in the Model tree with a new name, for example **Cube001**.
4. The copy sits exactly on top of the first shape, so you cannot see it yet. Move it: change its **Placement → Position** (see **Move** above).

![The copy (green) has been moved 35 mm back (y = 35)](images/ch02_copy.png){width=16cm}

> **Tip:** You can also press **Ctrl + C** (copy) and then **Ctrl + V** (paste).

### Delete

![Right-click a shape for this menu. Delete is near the middle](images/ch02_tree_menu.png){width=6cm}

1. Click the shape you want to remove (in the Model tree or in the 3D view).
2. Press the **Delete** key on the keyboard.
3. Or: right-click the shape's name in the Model tree and choose **Delete**.
4. The shape is gone.

![After Delete, the copy has gone](images/ch02_delete_after.png){width=16cm}

> **Tip:** Deleted the wrong thing? Press **Ctrl + Z** to bring it back.

## 2.3 Colours and Appearance (2 hr)

![Right-click a shape: Appearance, Toggle Transparency and Toggle Visibility are here](images/ch02_tree_menu.png){width=6cm}

New shapes are grey. You can paint each one a different colour, make it see-through, or hide it.

### Change colour

![The Display Properties panel. Click the Appearance button](images/ch02_display_panel.png){width=8cm}

1. Right-click the shape's name in the Model tree.
2. Choose **Appearance...** (or press **Ctrl + D**).
3. The **Display Properties** panel opens on the right.
4. Next to **Custom appearance**, click the **Appearance** button.

![The Material window. Click the colour box next to Diffuse color](images/ch02_appearance_editor.png){width=7cm}

5. A small **Material** window opens. Click the colour box next to **Diffuse color**. This is the main colour of the shape.

![Choose a colour, then click OK](images/ch02_color_picker.png){width=10cm}

6. A colour window opens. Click a colour square under **Basic colors**, or click in the big rainbow square.
7. Click **OK**.
8. Click **Close** in the Material window.
9. Click **Close** at the top of the Display Properties panel.
10. Click on empty space in the 3D view. Now you see the new colour (a selected shape always shows green).

![A red cube and a blue ball](images/ch02_coloured.png){width=12cm}

> **Tip:** For a quick surprise colour, right-click the shape and choose **Random Color**.

### Transparency

![The View tab: Shape Appearance and Transparency](images/ch02_view_tab.png){width=7cm}

Transparency means see-through, like glass.

1. Click the shape in the Model tree.
2. At the bottom of the Property view, click the **View** tab.
3. Find **Transparency**. It is **0** (not see-through at all).
4. Double-click the number, type **60** and press **Enter**. **100** would make it invisible.
5. Click the **Data** tab again when you are finished.

![The cube is now 60 % see-through. You can see its back edges](images/ch02_transparent.png){width=12cm}

> **Tip:** The **View** tab also has **Shape Appearance**. That is another way to change the colour. You can also press **V**, then **T**, to switch see-through on and off.

### Hide and show objects

![The ball is hidden. Its name is grey in the Model tree](images/ch02_hidden.png){width=16cm}

Sometimes one shape is in the way. You can hide it without deleting it.

1. Click the shape in the Model tree.
2. Press the **Space bar**. The shape disappears from the 3D view. Its name in the tree turns grey.
3. To show it again, click its grey name and press the **Space bar** again.
4. You can also click the small **eye** in front of the name in the Model tree.

## 2.4 Mini Project: Build a Toy Block Set (2 hr)

![The finished toy block tower](images/ch02_p_final.png){width=12cm}

We will build a tower of coloured toy blocks, like children's wooden blocks: three cubes on the floor, two round pillars, a long flat plank, one more cube, and a pointed cone for the roof.

Use these sizes. All sizes are in mm.

| Block | Shape | Size | Position x, y, z | Colour |
|---|---|---|---|---|
| Cube | Cube | 20 × 20 × 20 | 0, 0, 0 | red |
| Cube001 | Cube | 20 × 20 × 20 | 20, 0, 0 | green |
| Cube002 | Cube | 20 × 20 × 20 | 40, 0, 0 | blue |
| Cylinder | Cylinder | Radius 8, Height 25 | 10, 10, 20 | yellow |
| Cylinder001 | Cylinder | Radius 8, Height 25 | 50, 10, 20 | yellow |
| Cube003 (plank) | Cube | 60 × 20 × 10 | 0, 0, 45 | orange |
| Cube004 | Cube | 20 × 20 × 20 | 20, 0, 55 | purple |
| Cone (roof) | Cone | Radius1 14, Radius2 0, Height 20 | 30, 10, 75 | red |

Start: click **Empty File**, and choose the **Part** workbench.

### Stage 1: Three cubes on the floor

![Stage 1: three cubes in a row](images/ch02_p1_base.png){width=12cm}

1. Click **Cube**. Set **Length**, **Width** and **Height** to **20**.
2. Paint it red (right-click → **Appearance...**, see lesson 2.3).
3. Make two more cubes the same way. A quick way: click the first cube and use **Edit → Duplicate Selection** twice.
4. Move the second cube to **x = 20** and the third to **x = 40** (**Placement → Position**).
5. Paint them green and blue.

### Stage 2: Two round pillars

![Stage 2: two yellow pillars stand on the outer cubes](images/ch02_p2_pillars.png){width=12cm}

1. Click **Cylinder**. Set **Radius** to **8** and **Height** to **25**.
2. Set its **Position** to **x = 10, y = 10, z = 20**. It now stands in the middle of the red cube. (The cubes are 20 mm high, so z = 20 puts the pillar on top.)
3. Paint it yellow.
4. Duplicate it, and move the copy to **x = 50, y = 10, z = 20**, on top of the blue cube.

![The second pillar selected, with its numbers in the Property view](images/ch02_p2_window.png){width=16cm}

### Stage 3: The plank

![Stage 3: an orange plank lies across the pillars](images/ch02_p3_plank.png){width=12cm}

1. Click **Cube**. Set **Length 60**, **Width 20**, **Height 10**.
2. Move it to **x = 0, y = 0, z = 45**. (20 for the cubes + 25 for the pillars = 45.)
3. Paint it orange.

### Stage 4: The top block

![Stage 4: a purple cube on the middle of the plank](images/ch02_p4_top.png){width=12cm}

1. Click **Cube**. Set all three sizes to **20**.
2. Move it to **x = 20, y = 0, z = 55**. (45 + 10 for the plank = 55.)
3. Paint it purple.

### Stage 5: The cone roof

![Stage 5: the red cone sits on the purple cube](images/ch02_p5_roof.png){width=12cm}

1. Click **Cone**. Set **Radius1** to **14**, **Radius2** to **0** and **Height** to **20**. Radius2 = 0 makes the top pointed.
2. Move it to **x = 30, y = 10, z = 75**. (x = 30 and y = 10 is the middle of the purple cube. 55 + 20 = 75 is its top.)
3. Paint it red.

![The whole tower, with all eight blocks in the Model tree](images/ch02_p6_window.png){width=16cm}

### Stage 6: Look at it and save your file

![The finished tower from a different side](images/ch02_p_final.png){width=12cm}

1. Press **0** for the 3D view, and **V, F** to fit it on the screen.
2. Look at it from the front (**1**), the top (**2**) and the right (**3**). Is every block sitting on the one below?
3. If a block floats or sinks, click it and check its **z** number.
4. Save your file: press **Ctrl + S**, type the name **toy-blocks**, and click **Save**.

> **Try this:** add your own blocks. Put a ball on each pillar, or build a second tower next to the first.

**Well done! You have finished Chapter 2.**

# Chapter 3: Drawing Shapes (Sketcher)

In this chapter you will draw flat shapes, like drawing on paper with a pencil and a ruler. These flat drawings are called **sketches**. In Chapter 4 you will turn them into solid objects.

We use the **Sketcher** workbench. Before each lesson:

1. Open FreeCAD.
2. On the Start page, click **Empty File**.
3. In the workbench box at the top, choose **Sketcher**.

## 3.1 What is a Sketch (2 hr)

### 2D drawing

![The Sketcher workbench in an empty file. The New sketch button is the first red button on the second row](images/ch03_sketcher_wb.png){width=16cm}

A **sketch** is a flat drawing. It has only two directions: left–right and up–down. We call this **2D** (two dimensions). A solid object, like the cube in Chapter 2, is **3D**: it also has depth.

Let us start a new sketch.

1. Click the **New sketch** button (the first red button with a small pencil, on the left of the second row of icons). You can also use the menu **Sketch → New sketch**.

![The Sketch Orientation window. Choose XY-plane and click OK](images/ch03_orientation.png){width=6cm}

2. A small window called **Sketch Orientation** opens. It asks which flat surface you want to draw on.
3. Choose **XY-plane**. This is the floor, seen from above.
4. Leave everything else as it is and click **OK**.

![An empty sketch. The Sketcher tools are at the top, the Tasks panel is on the right, and the Close button is in the red box](images/ch03_empty_sketch.png){width=16cm}

5. The view turns so you look straight down on the floor. You are now **inside** the sketch, ready to draw.
6. On the right is the **Tasks** panel. At its top is the **Close** button (in the red box). Click it when you have finished drawing.

![The most important Sketcher buttons](images/ch03_toolbar.png){width=16cm}

The Sketcher toolbar has many buttons. You only need these few:

- **Leave Sketch** (first button): the same as the **Close** button. It ends your drawing.
- **Point**: a single dot.
- **Polyline**: many lines joined end to end.
- **Line**: one straight line.
- **Arc**: part of a circle (we will not need it yet).
- **Circle**: a round shape. It sits in a group called **Conic**. The small arrow (**▾**) next to it opens other round shapes, such as an ellipse.
- **Rectangle**: a box shape with four corners.
- **Polygon**: shapes with equal sides, such as a triangle or a hexagon. Its small arrow opens the list.
- **Dimension**: gives a line or circle an exact size in mm.

> **Tip:** Hold the mouse still over a button for a moment. A small note shows its name.

![After Close, the sketch is shown in the normal 3D view and appears in the Model tree](images/ch03_after_close.png){width=16cm}

7. Click **Close** now. The view turns back to 3D, and **Sketch** appears in the Model tree.
8. To go back into a sketch later, **double-click** its name (**Sketch**) in the Model tree.

> **Tip:** Pressing **Esc** also leaves the sketch, when no drawing tool is active.

### Grid and points

![Two points drawn on the grid. The small green dot is the origin](images/ch03_points.png){width=16cm}

Inside a sketch you see a pattern of thin lines, like squared paper. This is the **grid**. It helps you see sizes and keep things straight.

- The two darker lines that cross are the **axes**. The flat one goes left–right (**X**). The upright one goes up–down (**Y**).
- Where they cross is the **origin**, the centre point of the sketch. Many of our drawings will start here.

> **Tip:** If you do not see the grid, look at the **Sketch Edit** part of the Tasks panel. At its right end is a small button with a spanner (wrench) and a little arrow (**▾**). Click it and tick **Display grid**.

Now draw some points:

1. Double-click **Sketch** in the Model tree to go back into it (or start a new sketch).
2. Click the **Point** button (a red dot in a circle).
3. Click anywhere on the grid. A dot appears.
4. Click two more places. Each click makes another point.
5. Press **Esc** (or right-click) to stop the Point tool.

> **Tip:** Press **Esc** once to stop a tool. Press it a second time and you leave the sketch. If you leave by mistake, just double-click **Sketch** in the Model tree.

### Lines and circles

![Draw a line: click where it starts, then click where it ends](images/ch03_line.png){width=16cm}

**Draw a line**

1. Click the **Line** button (a red line with a dot at each end).
2. Click on the origin (where the two axes cross). This is the start of the line.
3. Move the mouse up and to the right. A line follows the mouse.
4. Click again. This is the end of the line.
5. Press **Esc** to stop the Line tool.

![Draw a circle: click the centre, then click to set how big it is](images/ch03_circle.png){width=16cm}

**Draw a circle**

1. Click the **Circle** button (a red circle with a dot in the middle).
2. Click where you want the **centre** of the circle.
3. Move the mouse away from the centre. A circle grows.
4. Click when it is the size you like.
5. Press **Esc** to stop the tool.
6. Click **Close** at the top of the Tasks panel.

> **Tip:** Made a mistake? Press **Ctrl + Z** to undo it.

**Practice:** make a new sketch. Draw three points, two lines and two circles. Then close the sketch.

## 3.2 Drawing Basic Shapes (3 hr)

![The Rectangle button is in the red circle. Its options appear at the top of the Tasks panel](images/ch03_rect_tool.png){width=16cm}

In this lesson you will draw shapes with exact sizes. You draw the shape roughly first, then tell FreeCAD the exact size with the **Dimension** tool. A size you give is called a **dimension**. It shows on the drawing in red, like this: **40 mm**.

Start a new sketch on the **XY-plane** for each shape (see lesson 3.1).

### Rectangle

1. Click the **Rectangle** button (a red square with a dot on two corners).
2. **Rectangle Parameters** appears at the top of the Tasks panel. Leave it as it is.
3. Click on the origin. This is the first corner.
4. Move the mouse up and to the right, and click. This is the opposite corner. A rectangle appears.
5. Press **Esc** to stop the tool.

Now give it exact sizes:

6. Click the **Dimension** button (a red line with arrows, near the middle of the toolbar). You can also press **D**.
7. Click the **bottom line** of the rectangle.
8. Move the mouse a little below the line and click on empty space. This puts the size there.

![A small window asks for the length. Type the number and click OK](images/ch03_edit_dim.png){width=7cm}

9. A small window opens with **Length**. Type **40** and click **OK** (or press **Enter**).
10. Click the **right line** of the rectangle. Move the mouse to the right, click on empty space, type **30** and click **OK**.
11. Press **Esc** to stop the Dimension tool.

![A rectangle 40 mm wide and 30 mm high. It turns green when every size is fixed](images/ch03_rect.png){width=16cm}

12. The rectangle is now exactly **40 mm** wide and **30 mm** high.
13. It turns **green**, and the Tasks panel says **Fully constrained**. Green means every size and position is fixed. It cannot change by accident.

> **Tip:** The small red marks (**—** and **|**) on the lines mean "this line is kept straight across" and "this line is kept straight up". FreeCAD adds them by itself.

### Triangle

![A triangle 40 mm wide and 30 mm high, drawn with Polyline](images/ch03_triangle.png){width=16cm}

A triangle has three straight sides. We draw it with **Polyline**, which makes lines joined end to end.

1. Click the **Polyline** button (red lines joined at red dots).
2. Click on the origin. This is the first corner.
3. Move the mouse to the right, along the X axis, and click. This is the second corner.
4. Move the mouse up and back to the middle, and click. This is the top of the triangle.
5. Move the mouse back to the **first corner** (the origin). When the mouse is exactly on it, a small symbol appears next to the cursor. Click.
6. The triangle is closed. Press **Esc** to stop the tool.
7. Click the **Dimension** button. Click the bottom line, click below it, type **40**, click **OK**.
8. To set the height: click the **top point**, then click the **bottom line**. Move the mouse to the side so you see an up-and-down size, click on empty space, type **30**, click **OK**.
9. Press **Esc**.

> **Tip:** If your hand shakes, do not worry about clicking exactly. Draw roughly, then type the exact sizes with **Dimension**.

### Circle

![A circle with a radius of 15 mm (R15 mm)](images/ch03_circle_r.png){width=16cm}

1. Click the **Circle** button.
2. Click on the origin for the centre.
3. Move the mouse out and click.
4. Click the **Dimension** button.
5. Click the circle's edge (the round line).
6. Move the mouse outside the circle and click on empty space.
7. A small window opens. Type **15** and click **OK**.
8. Press **Esc**. The circle turns green. Its **radius** is **15 mm** (shown as **R15 mm**). Remember: the radius is the distance from the centre to the edge.

> **Tip:** If the window asks for a **Diameter** instead (the full width across), type **30**. A diameter is always two times the radius.

### Polygon

![The Polygon list. Click the small arrow next to the Polygon button to open it](images/ch03_polygon_menu.png){width=6cm}

A **regular polygon** is a shape whose sides are all the same length: a triangle, a square, a pentagon (5 sides), a hexagon (6 sides, like a nut or a honeycomb) and more.

1. Click the small arrow (**▾**) next to the **Polygon** button.
2. The list opens: **Triangle, Square, Pentagon, Hexagon, Heptagon, Octagon, Polygon**.
3. Click **Hexagon**.

![A hexagon. The blue dashed circle is a helper that touches every corner](images/ch03_hexagon.png){width=16cm}

4. Click on the origin for the centre.
5. Move the mouse out and click. A hexagon appears.
6. A blue dashed circle goes round it. This is a **helper circle**. It is only there to keep the six sides equal. It will not become part of your object.
7. Press **Esc**.
8. To set the size, click **Dimension**, click the blue dashed circle, click on empty space, type a radius (for example **20**), and click **OK**.

> **Tip:** The **Triangle** in this list always makes a triangle with three equal sides. Use **Polyline** (as above) when you want a triangle of any shape.

**Practice:** in one sketch, draw a rectangle 60 × 20, a circle with radius 10 and a pentagon. Then close the sketch.

## 3.3 Editing Shapes (3 hr)

Nobody draws perfectly the first time. In this lesson you change a drawing after you have made it.

Double-click **Sketch** in the Model tree to go into the sketch you want to change.

### Move points

![Click the top point of the triangle (red circle) and drag it](images/ch03_point_selected.png){width=16cm}

Every line has a point at each end. You can drag these points to change the shape.

1. Draw a triangle with **Polyline** (lesson 3.2), but do **not** add any dimensions.
2. Move the mouse over the top point. It lights up.
3. Press the left mouse button on it, keep holding, and move the mouse to the left. Then let go.

![The top point has moved. Both lines joined to it moved too](images/ch03_point_moved.png){width=16cm}

4. The point has moved, and both lines joined to it stretched with it.

> **Tip:** A point that has its size fixed with a dimension (green lines) will not move when you drag it. Change its number instead (see the next section).

> **Tip:** If you drag something by mistake, press **Ctrl + Z**.

### Change size

![The rectangle from lesson 3.2, 40 mm wide](images/ch03_rect.png){width=16cm}

To change a size, change its number. This is easier and more exact than dragging.

1. Go into the sketch with the 40 × 30 rectangle from lesson 3.2.
2. **Double-click** the red number **40 mm**.

![Type the new number in the Length box](images/ch03_edit_dim.png){width=7cm}

3. The small window opens. The number **40** is already highlighted (coloured).
4. Type **50**. It replaces the old number.
5. Click **OK** (or press **Enter**).

![The rectangle is now 50 mm wide](images/ch03_rect_50.png){width=16cm}

6. The rectangle grows to **50 mm** wide. The height stays 30 mm.

> **Tip:** You can also find all sizes in the Tasks panel, in the **Constraints** list. Double-click a line with a number, for example **Constraint6 (40 mm)**, to change it.

### Delete lines

![Click a line to select it. It turns light blue (red box)](images/ch03_line_selected.png){width=16cm}

1. Go into a sketch with a rectangle.
2. Click the **right line** of the rectangle. It changes colour to show it is selected.
3. Press the **Delete** key on the keyboard.

![The right line is gone. The rectangle is now open on one side](images/ch03_line_deleted.png){width=16cm}

4. The line is gone. Any dimension that belonged to it is deleted too.

> **Tip:** Deleted the wrong line? Press **Ctrl + Z** to bring it back.

**Practice:** draw a rectangle. Delete its top line. Drag the two loose top corners to new places. Then press **Ctrl + Z** several times to go back.

## 3.4 Mini Project: Draw a House (2 hr)

![The finished house drawing](images/ch03_house_final.png){width=12cm}

We will draw a simple house, like a child's drawing: a box for the walls, a pointed roof, a door and two square windows. You will use everything from this chapter.

Use these sizes. All sizes are in mm.

| Part | Shape | Size |
|---|---|---|
| Walls | Rectangle, starting at the origin | 100 wide × 60 high |
| Roof | Two lines of the same length | 40 high |
| Door | Rectangle on the bottom line, no bottom line | 20 wide × 35 high, 40 from the left wall |
| Windows | Two rectangles | 16 × 16 each |

Start: click **Empty File**, choose the **Sketcher** workbench, click **New sketch**, choose **XY-plane** and click **OK**.

### Stage 1: The walls

![Stage 1: a rectangle 100 mm wide and 60 mm high](images/ch03_house1_walls.png){width=16cm}

1. Click **Rectangle**.
2. Click on the origin for the bottom-left corner.
3. Move up and to the right and click. Press **Esc**.
4. Click **Dimension**. Click the bottom line, click below it, type **100**, click **OK**.
5. Click the right line, click to the right of it, type **60**, click **OK**. Press **Esc**.
6. The walls turn green: **Fully constrained**.

> **Tip:** If you cannot see the whole house, press **V**, then **F** (View Fit).

### Stage 2: The roof

![Stage 2a: two lines from the top corners meet at the top of the roof](images/ch03_house2_roof_lines.png){width=16cm}

1. Click **Line**.
2. Click exactly on the **top-left corner** of the walls. A small symbol next to the cursor shows that the line will stick to the corner.
3. Move up and to the middle, above the house, and click. This is the top of the roof.
4. Click **Line** again. Click on the **top of the roof** (the point you just made), then click on the **top-right corner** of the walls.
5. Press **Esc**.

> **Tip:** If a line end does not stick to a corner, click the line end, hold **Ctrl** and click the corner, then click the **Coincident Constraint** button (a red dot between two lines). This joins the two points together.

![Stage 2b: the roof lines are equal (=) and the roof is 40 mm high](images/ch03_house2_roof.png){width=16cm}

6. Make the two roof lines the same length: click the left roof line, hold **Ctrl**, click the right roof line. Then click the **Equal Constraint** button (a red **=** sign). A small **=** mark appears on each line. Now the top of the roof sits exactly in the middle.
7. Set the roof height: click **Dimension**. Click the **top of the roof**, then click the **top line of the walls**. Move the mouse to the side so you see an up-and-down size. Click on empty space, type **40**, click **OK**. Press **Esc**.
8. The whole drawing turns green.

### Stage 3: The door

![Stage 3: a rectangle on the bottom line for the door](images/ch03_house3_door.png){width=16cm}

1. Click **Rectangle**.
2. Click **on the bottom line** of the walls, a little left of the middle. The small symbol shows the corner sticks to the line.
3. Move up and to the right, and click. Press **Esc**.
4. Click **Dimension**. Click the door's top line, click above it, type **20**, click **OK**.
5. Click the door's right line, click beside it, type **35**, click **OK**.
6. Set where the door is: click the **bottom-left corner of the house** (the origin), then the **bottom-left corner of the door**. Move the mouse a little down so you see a left-to-right size. Click, type **40**, click **OK**. Press **Esc**.

### Stage 4: Remove the door's bottom line

![Stage 4a: click the door's bottom line (red box). It lies on top of the wall's bottom line](images/ch03_house4_door_select.png){width=16cm}

A real door has no line at the bottom. You walk straight through it.

1. Zoom in close to the bottom of the door (roll the mouse wheel).
2. Click the **door's bottom line**, between the two door corners. Check that only that short piece changes colour, not the whole bottom of the house.
3. Press **Delete**.

![Stage 4b: the door now has only three sides](images/ch03_house4_door_done.png){width=16cm}

4. The door now has three sides: left, top and right.

> **Tip:** If the whole bottom wall line disappears, press **Ctrl + Z** and try again, clicking a little closer to the middle of the door.

### Stage 5: Two windows

![Stage 5: one window on each side of the door](images/ch03_house5_windows.png){width=16cm}

1. Click **Rectangle**.
2. Draw a small square to the left of the door, about halfway up the wall.
3. Draw another small square to the right of the door, at about the same height.
4. Press **Esc**.

### Stage 6: Window sizes

![Stage 6: both windows are 16 × 16 mm](images/ch03_house6_dims.png){width=16cm}

1. Click **Dimension**.
2. Click the top line of the left window, click above it, type **16**, click **OK**.
3. Click the right line of the left window, click beside it, type **16**, click **OK**.
4. Do the same for the right window: **16** wide and **16** high.
5. Press **Esc**.
6. Check every size. To change one, double-click its red number and type the new number (lesson 3.3).

> **Tip:** The windows can still be dragged to a nicer place. Their size stays 16 × 16.

### Stage 7: Close the sketch and save your file

![Stage 7: the finished house sketch in the 3D view](images/ch03_house7_closed.png){width=16cm}

1. Click **Close** at the top of the Tasks panel (or press **Esc**).
2. The house is shown in the 3D view, lying flat on the floor.
3. Press **2** to look at it from the top, and **V, F** to fit it on the screen.
4. Save your file: press **Ctrl + S**, type the name **my-house**, and click **Save**.

> **Try this:** go back into the sketch (double-click **Sketch** in the Model tree). Add a round window in the roof with **Circle**, or a chimney with **Rectangle**.

**Well done! You have finished Chapter 3.**

# Chapter 4: From 2D to 3D

In Chapter 3 you drew flat shapes. Now you will make them **3D**. A flat drawing is like a cookie cutter. In this chapter you push the cutter up to make a solid shape, and push it down to cut a hole.

We use the **Part Design** workbench. It builds one solid part, step by step, from your sketches.

## 4.1 Making Shapes Pop Out (Extrude / Pad) (3 hr)

**Pad** takes a flat sketch and pulls it up into a solid block. (Other programs call this *Extrude*.)

### Make a Body

![Choose Part Design, then click New Body](images/ch04_pd_start.png){width=16cm}

A **Body** is a box that holds your part. Every Part Design model starts with one.

1. Click **File**, then **New**. An empty page opens.
2. Click the workbench box at the top and choose **Part Design**.
3. Click the **Body** button (1, the blue cube). Or click **New Body** in the **Tasks** panel on the right.
4. A new item called **Body** appears in the Model tree.

> **Tip:** The Body name turns **bold** in the tree. Bold means "this is the Body I am working on".

### Draw the sketch

![Click New Sketch](images/ch04_new_sketch.png){width=16cm}

1. Click the **New Sketch** button (1). It is just to the right of the Body button.

![Choose the XY-plane and click OK](images/ch04_sketch_plane.png){width=16cm}

2. The **Select attachment** list opens on the right. This asks: "Where should I put the paper?"
3. Click **XY-plane (Base plane)** (1). This is the flat floor.
4. Click **OK** (2). The view turns to look straight down. You are now in the Sketcher.

![A rectangle 40 mm wide and 30 mm deep](images/ch04_sketch_rect.png){width=16cm}

5. Click the **Rectangle** tool (1).
6. Click once on the **origin**, the point where the red and green lines cross. Move the mouse up and to the right, and click again.
7. Set the sizes, like in Chapter 3: make the width **40 mm** and the depth **30 mm**.
8. The **Sketch Edit** box should say **Fully constrained** in green.
9. Click **Close** (2). You are back in 3D.

> **Tip:** If the green "Fully constrained" words do not appear, the rectangle is not fixed in place yet. It still works for Pad, so do not worry.

### Pad the sketch

![The Pad Parameters panel](images/ch04_pad_dialog.png){width=16cm}

1. Click the sketch in the Model tree (it is called **Sketch**).
2. Click the **Pad** button. It is the first button on the third row: a yellow block with an arrow.
3. The **Pad Parameters** panel opens. A green preview shows the block.
4. Click in the **Length** box (1). Type **10** and press **Enter**.
5. Click **OK** (2).

![Your first padded block](images/ch04_pad_result.png){width=12cm}

6. Your flat rectangle is now a solid block, 10 mm tall. The sketch is hidden inside the **Pad** in the tree.

### Change the height later

![The same block with Length 20 mm](images/ch04_pad_taller.png){width=12cm}

1. Double-click **Pad** in the Model tree. The **Pad Parameters** panel opens again.
2. Change **Length** to **20** and click **OK**. The block grows taller.
3. Change it back to **10**, because we use this block in the next lesson.
4. Save your file: press **Ctrl + S**, type **my-first-pad**, click **Save**.

> **Tip:** You can always double-click a step in the tree to change it. FreeCAD remembers every step.

## 4.2 Cutting Shapes (Pocket) (3 hr)

**Pocket** is the opposite of Pad. It uses a sketch to cut a hole into the solid. We will cut a round hole in the top of the block from 4.1.

### Sketch on the top face

![Click the top face, then click New Sketch](images/ch04_pocket_face.png){width=16cm}

1. Click once on the **top face** of the block. It changes colour (selected).
2. Click the **New Sketch** button (1). FreeCAD puts the new paper right on that face. No list opens this time.

![A circle 16 mm across in the middle of the top face](images/ch04_pocket_sketch.png){width=16cm}

3. Click the **Circle** tool (1).
4. Click near the middle of the face for the centre, move the mouse out, and click again.
5. Set the circle's **diameter** to **16 mm**, like in Chapter 3.
6. If you want it exactly in the middle, set the centre **20 mm** from the left and **15 mm** from the front.
7. Click **Close** (2).

### Pocket the sketch

![The Pocket Parameters panel](images/ch04_pocket_dialog.png){width=16cm}

1. Make sure the new sketch (**Sketch001**) is selected in the tree.
2. Click the **Pocket** button (1). It looks like a block with a hole.
3. The **Pocket Parameters** panel opens. A red preview shows what will be cut away.
4. In **Length** (2), type **5** and press **Enter**.
5. Click **OK** (3).

![A round hole 5 mm deep](images/ch04_pocket_result.png){width=12cm}

6. There is now a round hole, 5 mm deep, in the top of the block.

### A hole all the way through

![Type set to Through all](images/ch04_pocket_through.png){width=12cm}

1. Double-click **Pocket** in the tree.
2. In the **Type** list, choose **Through all**. The hole now goes right through the block.
3. Click **OK**. Then press **Ctrl + Z** (Undo) if you want the 5 mm hole back.
4. Save your file: press **Ctrl + S**.

> **Remember:** **Pad** adds material. **Pocket** takes material away.

## 4.3 Combining Shapes (3 hr)

You can also join two ready-made shapes, cut one with another, or keep only the part where they overlap. For this we use the **Part** workbench and its simple shapes from Chapter 2.

![A cube and a cylinder that overlap](images/ch04_bool_start3d.png){width=12cm}

Get ready:

1. Click **File**, then **New**. Choose the **Part** workbench.
2. Click **Cube**. In the Property view set **Length 30**, **Width 30**, **Height 20**.
3. Click **Cylinder**. Set **Radius 12** and **Height 30**. Set its **Placement** position to **x 30**, **y 15**, **z -5**.
4. The cylinder now pokes into the side of the cube.

![Select both shapes. The three buttons: 1 Union, 2 Cut, 3 Intersection](images/ch04_bool_select.png){width=16cm}

**How to select two shapes:** click the first shape in the tree. Hold down the **Ctrl** key and click the second one. Both change colour.

![The same tools are in the Part menu, under Boolean](images/ch04_bool_menu.png){width=10cm}

> **Tip:** The tools are also in the menu: **Part**, then **Boolean** (1), then **Cut**, **Union** or **Intersection** (2).

### Add

![Union: the two shapes become one](images/ch04_union.png){width=12cm}

1. Select the **Cube**, then **Ctrl**-click the **Cylinder**.
2. Click the **Union** button (1 in the picture above), or **Part**, **Boolean**, **Union**.
3. The two shapes become one solid, called **Fusion** in the tree.

> **In Part Design:** a **Pad** on a body is also an "add".

### Cut

![Cut: the cylinder takes a bite out of the cube](images/ch04_cut.png){width=12cm}

1. Press **Ctrl + Z** to undo the Union (or make a new cube and cylinder).
2. Select the **Cube first**, then **Ctrl**-click the **Cylinder**.
3. Click the **Cut** button (2 in the picture above), or **Part**, **Boolean**, **Cut**.
4. The cylinder disappears and takes a round bite out of the cube.

![The order matters: cylinder first, then cube](images/ch04_cut_reverse.png){width=12cm}

5. **The order matters.** The **first** shape you click is kept. The second shape is the knife. If you click the cylinder first, the cube cuts the cylinder instead.

![The Cut item in the tree holds the cube and the cylinder](images/ch04_cut_full.png){width=16cm}

6. Look at the tree. The new **Cut** item holds the cube and the cylinder inside it. Click the small arrow next to **Cut** to see them. You can still change their sizes.

> **In Part Design:** a **Pocket** is also a "cut".

### Intersect

![Intersection: only the shared part is left](images/ch04_common.png){width=12cm}

1. Undo again, or make a new cube and cylinder.
2. Select the **Cube**, then **Ctrl**-click the **Cylinder**.
3. Click the **Intersection** button (3 in the picture above), or **Part**, **Boolean**, **Intersection**.
4. Only the piece that was inside **both** shapes is left. It is called **Common** in the tree.
5. Save your file: press **Ctrl + S**, type **combining**, click **Save**.

## 4.4 Mini Project: Make a Toy Brick (like LEGO) (3 hr)

We will build a classic 2 by 4 toy brick, like LEGO: a block with 8 round studs on top and a hollow underside. We use real brick sizes:

- Block: **31.8 mm** long, **15.8 mm** wide, **9.6 mm** tall
- Studs: **4.8 mm** across, **1.7 mm** tall, **8 mm** apart
- Walls underneath: **1.2 mm** thick

![The finished toy brick](images/ch04_brick_done.png){width=12cm}

![The hollow underside](images/ch04_brick_under.png){width=10cm}

### Stage 1: Draw the base rectangle

![Rectangle 31.8 mm by 15.8 mm](images/ch04_brick_sketch1.png){width=16cm}

1. Click **File**, **New**. Choose the **Part Design** workbench.
2. Click **Body**, then **New Sketch**. Choose **XY-plane** and click **OK**.
3. Click the **Rectangle** tool (1). Start on the origin and draw a rectangle.
4. Set the width to **31.8 mm** and the depth to **15.8 mm**.
5. Click **Close** (2).

### Stage 2: Pad the block

![Pad with Length 9.6 mm](images/ch04_brick_pad_dialog.png){width=16cm}

1. Select **Sketch** and click **Pad**.
2. Type **9.6** in **Length** (1). Click **OK** (2).

![The solid block](images/ch04_brick_block.png){width=12cm}

3. You now have a solid block.

### Stage 3: Draw the hollow

![A smaller rectangle 1.2 mm in from each side](images/ch04_brick_sketch2.png){width=16cm}

1. Click **New Sketch** again. Choose **XY-plane** again and click **OK**. (This is the bottom of the block.)
2. Draw a second rectangle (1) inside the first one.
3. Set its size to **29.4 mm** by **13.4 mm**.
4. Set its bottom-left corner **1.2 mm** to the right of the origin and **1.2 mm** up. Now the gap all round is 1.2 mm.
5. Click **Close** (2).

> **Tip:** If the solid block hides your drawing, press **Q** then **S** (**Toggle Section View**). Press **Q, S** again to switch it off.

> **Where do 29.4 and 13.4 come from?** 31.8 − 1.2 − 1.2 = 29.4, and 15.8 − 1.2 − 1.2 = 13.4.

### Stage 4: Pocket the underside

![Pocket 8.4 mm deep, Reversed ticked](images/ch04_brick_pocket_dialog.png){width=16cm}

1. Select **Sketch001** and click **Pocket**.
2. Type **8.4** in **Length** (1). This leaves a 1.2 mm roof (9.6 − 8.4 = 1.2).
3. Tick **Reversed** (2). Without it, FreeCAD cuts downward into empty space. With it, it cuts up into the block.
4. Click **OK** (3).

![The brick is now hollow underneath](images/ch04_brick_bottom_flat.png){width=12cm}

5. Turn the view to look from below (hold the wheel and the left button and move the mouse). The brick is hollow.

### Stage 5: Draw one stud

![The top face of the brick is where the studs go](images/ch04_brick_topface.png){width=12cm}

1. Press **0** for the 3D view. Click the **top face** of the brick. It changes colour to show it is selected.
2. Click **New Sketch**.

![One circle, 4.8 mm across, near the corner](images/ch04_brick_sketch3.png){width=16cm}

3. Click the **Circle** tool (1). Draw a circle near the front-left corner.
4. Set its **diameter** to **4.8 mm**.
5. Set its centre **3.9 mm** from the origin to the right, and **3.9 mm** up.
6. Click **Close** (2).

### Stage 6: Pad the stud

![The first stud](images/ch04_brick_onestud.png){width=12cm}

1. Select **Sketch002** and click **Pad**.
2. Type **1.7** in **Length**. Click **OK**.
3. One stud is done. Now we copy it, instead of drawing seven more.

### Stage 7: Copy the stud with Linear Pattern

![The Linear Pattern panel with two directions](images/ch04_brick_pattern_dialog.png){width=16cm}

A **Linear Pattern** copies a step in a straight line, like stamping a row.

1. Click **Pad001** (the stud) in the tree.
2. Click the **Linear Pattern** button (1). (Or use the menu **Part Design**, **Transformation Features**, **Linear Pattern**.)
3. Under **Direction** (2): choose **Horizontal sketch axis**, set **Mode** to **Spacing**, **Spacing** to **8**, and **Occurrences** to **4**. Now there is a row of 4 studs.
4. Tick **Direction 2** (3).
5. Under it (4): choose **Vertical sketch axis**, set **Mode** to **Spacing**, **Spacing** to **8**, and **Occurrences** to **2**. Now there are 2 rows.
6. Click **OK** (5). You have 8 studs.

> **Tip:** If the studs go off the edge of the brick, click the small arrows button next to the direction name. It flips the direction.

### Stage 8: Colour and save

![The finished brick in FreeCAD](images/ch04_brick_full.png){width=16cm}

1. Right-click **Body** in the tree and choose **Appearance**. Pick a bright red, like in Chapter 2.
2. Press **0** and then **V, F** to see the whole brick.
3. Save your file: press **Ctrl + S**, type **toy-brick**, click **Save**.

> **Real toy bricks** also have round tubes inside, so they grip each other. We leave them out to keep this first brick simple.

**Well done! You have finished Chapter 4.**

# Chapter 5: Fun Object Projects (12 Hours)

Now you know enough to build real toys. Each project uses the simple shapes from Chapter 2 (in the **Part** workbench) and the joining tools from Chapter 4. Take your time. Each stage is small, and you can stop after any stage and save.

**Three things you will use again and again:**

- **Make a shape:** click its button on the Part toolbar: **Cube**, **Cylinder**, **Sphere**, **Cone**, **Torus**.
- **Set the size:** click the shape in the tree, then type the numbers in the **Property view** (Data tab).
- **Move or turn it:** click the shape, then **Edit**, **Placement…**. Type the numbers and click **OK**.

> **Tip:** All sizes are in millimetres (mm). Type only the number, FreeCAD adds "mm" for you.

## 5.1 Build a Toy Car (3 hr)

We will build a little car: a long body, a cabin on top, and four wheels. Then we add hubcaps and headlights.

![The finished toy car](images/ch05_car_done.png){width=12cm}

### Stage 1: The car body

![Click Cube, then set its size](images/ch05_car_body_full.png){width=16cm}

1. Click **File**, **New**. Choose the **Part** workbench.
2. Click the **Cube** button (1).
3. In the Property view set **Length 60**, **Width 30**, **Height 15**.
4. Open **Placement** and set the position **z** to **8**. This lifts the body up so the wheels fit under it.
5. Right-click the label **Cube** in the tree, choose **Rename**, type **Body** and press **Enter**.

![The car body](images/ch05_car_s1.png){width=12cm}

### Stage 2: The cabin

![The cabin on top](images/ch05_car_s2.png){width=12cm}

1. Click **Cube** again.
2. Set **Length 30**, **Width 26**, **Height 12**.
3. Set the position to **x 15**, **y 2**, **z 23**. It now sits in the middle of the body.
4. Rename it **Cabin**.

### Stage 3: The first wheel

![The Placement panel for the wheel](images/ch05_car_placement.png){width=16cm}

A cylinder stands up straight. A wheel must lie on its side, so we turn it.

1. Click **Cylinder**. Set **Radius 8** and **Height 5**. Rename it **Wheel**.
2. With the wheel selected, click **Edit**, then **Placement…**. The **Placement** panel opens.
3. Under **Translation** (1) type **x 12**, **y -5**, **z 8**.
4. Under **Rotation** (2) type the **Axis** as **1**, **0**, **0** (this means "turn around the X direction"). Type **Angle -90**.
5. Click **OK** (3).

![One wheel on the car](images/ch05_car_s3.png){width=12cm}

### Stage 4: Three more wheels

![Four wheels](images/ch05_car_s4.png){width=12cm}

1. Click **Wheel** in the tree. Click **Edit**, then **Duplicate Selection**. A copy appears in the same place.
2. Open **Edit**, **Placement…** for the copy and change only the **Translation** to **x 48**, **y -5**, **z 8**. Click **OK**.
3. Make two more copies the same way, at:
   - **x 12**, **y 30**, **z 8**
   - **x 48**, **y 30**, **z 8**
4. Now the car has four wheels.

> **Tip:** **Ctrl + C** then **Ctrl + V** also makes a copy.

### Stage 5: Hubcaps, lights and colour, then save

![The finished car with hubcaps and lights](images/ch05_car_done.png){width=12cm}

1. **Hubcaps:** make a **Cylinder** with **Radius 4**, **Height 1.5**, turned the same way as the wheels (**Axis 1, 0, 0**, **Angle -90**). Put copies at **x 12, y -6, z 8**, **x 48, y -6, z 8**, **x 12, y 35, z 8** and **x 48, y 35, z 8**.
2. **Headlights:** make two **Spheres** with **Radius 3**, at **x 60, y 6, z 17** and **x 60, y 24, z 17**.
3. **Colours:** right-click each part, choose **Appearance**, and pick a colour. In the picture: a blue body, a light blue cabin, black wheels and yellow hubcaps and lights.
4. Save your file: press **Ctrl + S**, type **toy-car**, click **Save**.

## 5.2 Build a Rocket (3 hr)

We will build a rocket: a tall body, a pointed nose, three fins, an engine nozzle and a round window.

![The finished rocket](images/ch05_rocket_done.png){width=10cm}

### Stage 1: The rocket body

![Click Cylinder, then set its size](images/ch05_rocket_body_full.png){width=16cm}

1. Click **File**, **New**. Choose the **Part** workbench.
2. Click the **Cylinder** button (1).
3. Set **Radius 10** and **Height 60**. Rename it **RocketBody**.

![The rocket body](images/ch05_rocket_s1.png){width=10cm}

### Stage 2: The nose cone

![Click Cone for the nose](images/ch05_rocket_nose_full.png){width=16cm}

1. Click the **Cone** button (1).
2. Set **Radius1 10** (the bottom), **Radius2 0** (the tip, a sharp point) and **Height 25**.
3. Set its position **z** to **60**, so it sits on top of the body. Rename it **Nose**.

![Body and nose](images/ch05_rocket_s2.png){width=10cm}

### Stage 3: The first fin

![One fin](images/ch05_rocket_s3.png){width=10cm}

1. Click **Cube**.
2. Set **Length 22**, **Width 2**, **Height 20**. A thin plate.
3. Set its position to **x 0**, **y -1**, **z 0**. Rename it **Fin**.

### Stage 4: Two more fins

![The Placement panel for the second fin](images/ch05_rocket_placement.png){width=16cm}

Rockets usually have three fins, spread evenly around: one every 120 degrees.

1. Select **Fin**. Click **Edit**, **Duplicate Selection**.
2. Select the copy and click **Edit**, **Placement…**.
3. Under **Translation** (1) type **x 0.87**, **y 0.50**, **z 0**.
4. Under **Rotation** (2) type the **Axis** as **0**, **0**, **1** (turn around the up direction) and **Angle 120**.
5. Click **OK** (3).
6. Make one more copy. Give it **x -0.87**, **y 0.50**, **z 0**, **Axis 0, 0, 1** and **Angle 240**.

![Three fins](images/ch05_rocket_s4.png){width=10cm}

> **Why the small numbers 0.87 and 0.50?** They keep each fin exactly in the centre after it turns. If you leave them at 0, the fin is only 1 mm off. Nobody will notice!

### Stage 5: Nozzle and window

![Nozzle at the bottom, window on the side](images/ch05_rocket_s5.png){width=10cm}

1. **Nozzle:** click **Cone**. Set **Radius1 8**, **Radius2 6**, **Height 6**. Set position **z** to **-6**, so it hangs under the body.
2. **Window:** click **Cylinder**. Set **Radius 4**, **Height 2**. Open **Edit**, **Placement…** and set **Translation x 0**, **y -9.5**, **z 42**, **Axis 1, 0, 0**, **Angle 90**. Click **OK**.

### Stage 6: Colour and save

![The finished rocket](images/ch05_rocket_done.png){width=10cm}

1. Right-click each part and choose **Appearance**. In the picture: a white body, a red nose and fins, a grey nozzle and a blue window.
2. Save your file: press **Ctrl + S**, type **rocket**, click **Save**.

## 5.3 Build a Cup (3 hr)

We will build a cup with a handle. The trick is the **order**: first join the handle to a solid cylinder, then hollow out the inside. That way the handle does not poke into the cup.

![The finished cup](images/ch05_cup_done.png){width=10cm}

### Stage 1: The outside of the cup

![A solid cylinder](images/ch05_cup_s1.png){width=10cm}

1. Click **File**, **New**. Choose the **Part** workbench.
2. Click **Cylinder**. Set **Radius 30** and **Height 80**.
3. Rename it **Outside**.

### Stage 2: The handle

![Click Torus for the handle](images/ch05_cup_handle_full.png){width=16cm}

A **Torus** is a ring, like a doughnut.

1. Click the **Torus** button (1).
2. Set **Radius1 18** (the size of the ring) and **Radius2 4** (how thick it is).
3. Click **Edit**, **Placement…**. Set **Translation x 30**, **y 0**, **z 40**. Set **Axis 1, 0, 0** and **Angle 90**. Click **OK**. The ring now stands up on the side of the cup.
4. Rename it **Handle**.

![The ring on the side of the cup](images/ch05_cup_s2.png){width=10cm}

### Stage 3: Join the handle (Union)

![Select both, then click Union](images/ch05_cup_union_select.png){width=16cm}

1. Click **Outside** in the tree. Hold **Ctrl** and click **Handle**.
2. Click the **Union** button (1).
3. A new item called **Fusion** appears. The cup and handle are one piece.

![Cup and handle joined](images/ch05_cup_s3.png){width=10cm}

### Stage 4: The inside shape

![The inside cylinder, 5 mm up from the bottom](images/ch05_cup_s4.png){width=10cm}

1. Click **Cylinder**. Set **Radius 26** and **Height 80**.
2. Set its position **z** to **5**. This leaves a 5 mm thick bottom.
3. Rename it **Inside**. Its top pokes out of the cup. That is fine.

### Stage 5: Hollow it out (Cut)

![Select Fusion first, then Inside, then click Cut](images/ch05_cup_cut_select.png){width=16cm}

1. Click **Fusion** in the tree **first**. Hold **Ctrl** and click **Inside**.
2. Click the **Cut** button (1).
3. The inside is taken away. The cup walls are 4 mm thick (30 − 26 = 4).

![A hollow cup](images/ch05_cup_s5.png){width=10cm}

### Stage 6: Colour and save

![The finished cup](images/ch05_cup_done.png){width=10cm}

1. Right-click **Cut** in the tree and choose **Appearance**. Pick your favourite colour.
2. Save your file: press **Ctrl + S**, type **cup**, click **Save**.

### Another way: spin a profile (Revolution)

A potter makes a cup by spinning clay. FreeCAD can do the same: draw **half** of the cup's side, then spin it all the way round. This uses the **Part Design** workbench.

![Half of the cup wall, drawn on the XZ-plane](images/ch05_cup_rev_sketch.png){width=16cm}

1. Click **File**, **New**. Choose **Part Design**. Click **Body**, then **New Sketch**.
2. This time choose **XZ-plane** (a wall standing up) and click **OK**.
3. With the **Polyline** tool, draw the cup's bottom and wall as one closed shape, starting on the origin. Go 30 mm to the right (the bottom), 80 mm up (the outside), 4 mm to the left (the rim), down until you are 5 mm above the bottom (the inside), then left back to the green line, and down to the origin.
4. The left edge must lie **on the green line**. That line is the spinning axis.
5. Click **Close**.

![The Revolution panel](images/ch05_cup_rev_dialog.png){width=16cm}

6. Select the sketch and click the **Revolution** button (1).
7. Check **Axis** says **Vertical sketch axis** and **Angle** is **360** (2). Click **OK** (3).

![A cup made by spinning](images/ch05_cup_rev_result.png){width=10cm}

8. A cup appears, made in one step. You could add a handle with a Torus, as above.

## 5.4 Build a Simple Robot (3 hr)

We will build a friendly robot from boxes, cylinders and balls.

![The finished robot](images/ch05_robot_done.png){width=10cm}

### Stage 1: The body

![Click Cube for the body](images/ch05_robot_body_full.png){width=16cm}

1. Click **File**, **New**. Choose the **Part** workbench.
2. Click the **Cube** button (1).
3. Set **Length 30**, **Width 20**, **Height 40**. Set position **z** to **30**, to leave room for the legs.
4. Rename it **RobotBody**.

![The robot body](images/ch05_robot_s1.png){width=10cm}

### Stage 2: The head

![The head on top](images/ch05_robot_s2.png){width=10cm}

1. Click **Cube**. Set **Length 20**, **Width 18**, **Height 18**.
2. Set the position to **x 5**, **y 1**, **z 72**.
3. Rename it **Head**.

### Stage 3: The eyes

![Two round eyes](images/ch05_robot_s3.png){width=10cm}

1. Click **Sphere**. Set **Radius 3**.
2. Set the position to **x 10**, **y 1**, **z 82**. Half the ball sticks out of the face.
3. Make a copy (**Edit**, **Duplicate Selection**) and move it to **x 20**, **y 1**, **z 82**.

### Stage 4: The arms

![Click Cylinder for the arm](images/ch05_robot_arm_full.png){width=16cm}

1. Click the **Cylinder** button (1). Set **Radius 4** and **Height 32**.
2. Set the position to **x -5**, **y 10**, **z 36**. It hangs at the left side.
3. Make a copy and move it to **x 35**, **y 10**, **z 36**, for the right arm.

![Two arms](images/ch05_robot_s4.png){width=10cm}

### Stage 5: The legs

![Two legs](images/ch05_robot_s5.png){width=10cm}

1. Click **Cylinder**. Set **Radius 5** and **Height 30**.
2. Set the position to **x 8**, **y 10**, **z 0**.
3. Make a copy and move it to **x 22**, **y 10**, **z 0**.

### Stage 6: The antenna

![An antenna with a red ball](images/ch05_robot_s6.png){width=10cm}

1. Click **Cylinder**. Set **Radius 1** and **Height 8**. Set the position to **x 15**, **y 10**, **z 90**.
2. Click **Sphere**. Set **Radius 2.5**. Set the position to **x 15**, **y 10**, **z 99**. It sits on top of the antenna.

### Stage 7: Face, buttons, colour and save

![The finished robot in FreeCAD](images/ch05_robot_done_full.png){width=16cm}

1. **Mouth:** click **Cube**. Set **Length 10**, **Width 1**, **Height 2**. Set the position to **x 10**, **y 0.5**, **z 76**.
2. **Buttons:** make two **Spheres** with **Radius 2**, at **x 10, y 0, z 55** and **x 20, y 0, z 55**.
3. **Colours:** right-click each part and choose **Appearance**. In the picture: a grey body and head, blue arms and legs, yellow eyes and red details.
4. Press **0**, then **V, F** to see the whole robot.
5. Save your file: press **Ctrl + S**, type **robot**, click **Save**.

> **Make it yours:** give your robot a bigger head, longer arms, or wheels instead of legs. Change one number at a time and see what happens.

**Well done! You have finished Chapter 5.**

# Chapter 6: Creativity Time (8 Hours)

In this chapter you are the designer. You will build a spinning top, a pig and a castle, and then paint and decorate your models. After each project you will have ideas of your own. Try them!

We use the **Part** workbench all the way through. You already know everything you need:

- **Make a shape:** click its button on the Part toolbar, or use the menu **Part → Primitives** and choose **Cube**, **Cylinder**, **Sphere**, **Cone** or **Torus**.
- **Set the size:** click the shape in the tree, then type the numbers in the **Property view** (Data tab).
- **Move or turn it:** click the shape, then **Edit → Placement…**. Type the numbers and click **OK**.
- **Rename it:** right-click its name in the tree, choose **Rename**, type the new name and press **Enter**.

> **Tip:** All sizes are in millimetres (mm). Type only the number, FreeCAD adds "mm" for you.

## 6.1 Make Your Own Toy (2 hr)

We will build a spinning top. It has only four parts. Then you will learn how to plan a toy of your own.

![The finished spinning top](images/ch06_top_finished.png){width=12cm}

### Plan your toy on paper

![The plan: four simple shapes, stacked from the bottom up](images/ch06_top_plan.png){width=12cm}

Every good toy starts with a simple drawing. Look at a real toy and ask: *which simple shapes is it made of?*

1. A spinning top is a **cone** (the pointed body), a flat **cylinder** (the disc), a thin **cylinder** (the handle) and a **sphere** (the knob).
2. Write the sizes next to each shape, like in the picture.
3. Write down how high each part starts. Here the disc starts at 25 (where the cone ends), the handle at 30 (on top of the disc) and the knob at 50 (the top of the handle).

> **Tip:** Keep the paper next to your computer. Tick each part when it is done.

### Stage 1: The cone body

![Click Cone, then set its size](images/ch06_top_cone.png){width=16cm}

1. Click **File → New**. Choose the **Part** workbench.
2. Click the **Cone** button.
3. In the Property view set **Radius1 1**, **Radius2 25** and **Height 25**. Radius1 is the bottom, so the cone now stands on its point.
4. Rename it **Body**.

![The cone's numbers in the Property view](images/ch06_top_cone_props.png){width=7cm}

> **Tip:** We use **1** and not **0** for the bottom. A tiny round tip is stronger than a sharp point, and it spins better.

### Stage 2: The disc

![The yellow disc on top of the cone](images/ch06_top_disc.png){width=16cm}

1. Click **Cylinder**. Set **Radius 25** and **Height 5**.
2. Open **Placement** and set the position **z** to **25**. The disc now sits on top of the cone.
3. Rename it **Disc**.

### Stage 3: The handle

![The blue handle](images/ch06_top_handle.png){width=16cm}

1. Click **Cylinder** again. Set **Radius 3** and **Height 20**.
2. Set the position **z** to **30**.
3. Rename it **Handle**.

### Stage 4: The knob

![The green knob on top](images/ch06_top_knob.png){width=16cm}

1. Click **Sphere**. Set **Radius 5**.
2. Set the position **z** to **50**. The ball sits on the end of the handle.
3. Rename it **Knob**.
4. Give each part a colour: right-click it, choose **Appearance**, and pick a colour (red body, yellow disc, blue handle, green knob).

![The top seen from the front](images/ch06_top_front.png){width=10cm}

### Stage 5: Join the parts and save

![After Union, the four parts are one object called Fusion](images/ch06_top_union.png){width=16cm}

Right now the top is four loose parts. **Union** glues them together into one object. You will need this in Chapter 7, when you send the top to a 3D printer.

1. Click **Body** in the tree. Hold **Ctrl** and click **Disc**, **Handle** and **Knob**. All four are selected.
2. Click the menu **Part → Boolean → Union**.
3. A new object called **Fusion** appears in the tree. The four parts are now inside it.
4. Each part keeps its own colour.
5. Save your file: press **Ctrl + S**, type **spinning-top**, click **Save**.

> **Tip:** Want to change a part later? Click the small arrow in front of **Fusion** in the tree. The four parts are still there. Change a number and the Fusion updates.

### Plan your own toy

![Planning is drawing simple shapes and writing their sizes](images/ch06_top_plan.png){width=10cm}

Now plan a toy of your own. Use the same four steps every time:

1. **Look:** choose a toy, real or from a picture.
2. **Break it up:** find the simple shapes in it: boxes, balls, tubes, cones and rings (a ring is a **Torus**).
3. **Measure:** write a size next to each shape. Start with round numbers like 10, 20 or 50.
4. **Stack:** build from the bottom up. Each new part starts where the part under it ends.

### More toy ideas

![Two more ideas: a stacking ring tower and a yo-yo](images/ch06_own_ideas.png){width=12cm}

Here are two toys made the same way:

- **Stacking rings:** a flat cylinder base (radius 30, height 6), a thin pole (radius 5, height 60), five **Torus** rings that get smaller towards the top, and a ball on top. A Torus has **Radius1** (the size of the ring) and **Radius2** (how thick it is).
- **Yo-yo:** two fat cylinders (radius 18, height 8) with a thin one between them (radius 4, height 6), all turned on their side (**Axis 1, 0, 0**, **Angle -90**).

More ideas: a rattle (a ball on a handle), a toy drum (a cylinder with two thin rings), a snowman (three balls and a cone nose), a rocket (you built one in Chapter 5).

**Practice:** build one toy of your own and save it.

## 6.2 Build a Simple Animal (2 hr)

We will build a friendly pig. Almost all of it is balls, with a few cones and cylinders.

![The finished pig](images/ch06_pig_finished.png){width=12cm}

### Stage 1: The body

![Click Sphere for the body](images/ch06_pig_body.png){width=16cm}

1. Click **File → New**. Choose the **Part** workbench.
2. Click **Sphere**. Set **Radius 20**.
3. Set the position **z** to **22**. This lifts the body up so the legs fit under it.
4. Rename it **Body**. Make it pink: right-click, **Appearance**, choose a light pink.

### Stage 2: The head and snout

![A smaller ball for the head](images/ch06_pig_head.png){width=12cm}

1. Click **Sphere**. Set **Radius 13**. Set the position to **x 24**, **y 0**, **z 30**. Rename it **Head** and make it pink.
2. The snout is a short cylinder lying on its side. Click **Cylinder**. Set **Radius 6** and **Height 6**. Rename it **Snout**.

![The Placement panel for the snout](images/ch06_pig_placement_panel.png){width=8cm}

3. With the snout selected, click **Edit → Placement…**.
4. Under **Translation** type **x 34**, **y 0**, **z 28**.
5. Under **Rotation** type the **Axis** as **0**, **1**, **0** and the **Angle** as **90**. This turns the cylinder so it points forward.
6. Click **OK**. Make the snout a darker pink.

### Stage 3: Four legs

![Four short legs](images/ch06_pig_legs.png){width=12cm}

1. Click **Cylinder**. Set **Radius 5** and **Height 12**. Set the position to **x 10**, **y 10**, **z 0**. Rename it **Leg1**.
2. Click **Edit → Duplicate Selection**. A copy appears in the same place. Move it to **x 10**, **y -10**.
3. Make two more copies and move them to **x -10**, **y 10** and **x -10**, **y -10**.

### Stage 4: The ears

![Two cone ears, tilted outwards](images/ch06_pig_ears.png){width=12cm}

1. Click **Cone**. Set **Radius1 5**, **Radius2 0**, **Height 8**. Rename it **EarLeft**.
2. Open **Edit → Placement…**. Type **x 22**, **y 8**, **z 39**. Under Rotation type the Axis **1**, **0**, **0** and Angle **-25**. Click **OK**.
3. Make a copy for the other ear. Set it to **x 22**, **y -8**, **z 39**, Axis **1**, **0**, **0**, Angle **25** (no minus sign this time).
4. Give both ears the darker pink.

### Stage 5: Eyes, tail and save

![The finished pig seen from the front](images/ch06_pig_front.png){width=10cm}

1. **Eyes:** two **Spheres** with **Radius 2**, at **x 34, y 5, z 35** and **x 34, y -5, z 35**. Make them black.
2. **Tail:** click **Part → Primitives → Torus**. Set **Radius1 3** and **Radius2 1**. Open **Edit → Placement…**, type **x -21**, **y 0**, **z 28**, Axis **0**, **1**, **0**, Angle **90**. Click **OK**. It is a little curly ring on the back.
3. Press **0** and then **V, F** to see the whole pig.
4. Save your file: press **Ctrl + S**, type **pig**, click **Save**.

> **Make it yours:** change the pink to brown and you have a bear cub. Make the ears long and pointed for a rabbit. Change one thing at a time.

## 6.3 Build a Castle (2 hr)

We will build a castle with four walls, four round towers with pointed roofs, a gate and battlements (the little blocks along the top of the walls).

![The finished castle](images/ch06_castle_battlements.png){width=12cm}

### Stage 1: Four walls

![Click Cube and set the first wall's size](images/ch06_castle_walls_win.png){width=16cm}

1. Click **File → New**. Choose the **Part** workbench.
2. Click **Cube**. Set **Length 100**, **Width 6**, **Height 25**. Rename it **FrontWall**.

![The wall's numbers](images/ch06_castle_wall_props.png){width=7cm}

3. Make three more walls the same way:
   - **BackWall:** Length **100**, Width **6**, Height **25**, position **x 0**, **y 94**.
   - **LeftWall:** Length **6**, Width **100**, Height **25**, position **x 0**, **y 0**.
   - **RightWall:** Length **6**, Width **100**, Height **25**, position **x 94**, **y 0**.
4. Choose a stone colour for all four (light grey or sand).

![Four walls make a square yard](images/ch06_castle_walls.png){width=12cm}

### Stage 2: Four towers

![The first tower, selected](images/ch06_castle_towers_win.png){width=16cm}

1. Click **Cylinder**. Set **Radius 10**, **Height 40**. Set the position to **x 3**, **y 3**. Rename it **Tower1**.
2. Make three copies (**Edit → Duplicate Selection**) and move them to the other corners:
   - **x 97**, **y 3**
   - **x 3**, **y 97**
   - **x 97**, **y 97**

![A tower on each corner](images/ch06_castle_towers.png){width=12cm}

### Stage 3: Pointed roofs

![A red cone roof on each tower](images/ch06_castle_roofs.png){width=12cm}

1. Click **Cone**. Set **Radius1 12**, **Radius2 0**, **Height 18**. Rename it **Roof1**.

![The roof's numbers: Radius2 is 0, so the cone has a point](images/ch06_castle_roof_props.png){width=7cm}

2. Set its position to **x 3**, **y 3**, **z 40** (on top of Tower1).
3. Make three copies and move them to **x 97, y 3**, **x 3, y 97** and **x 97, y 97**. Keep **z 40** for all of them.
4. Make the roofs red.

### Stage 4: Cut the gate

![A box where the gate will be](images/ch06_castle_gate_box.png){width=12cm}

To make a doorway we cut a box out of the front wall, like in Chapter 4.

1. Click **Cube**. Set **Length 20**, **Width 12**, **Height 16**. Set the position to **x 40**, **y -3**, **z 0**. Rename it **Gate**. It pokes through the front wall.

![Select the wall first, then the gate box](images/ch06_castle_gate_select.png){width=16cm}

2. Click **FrontWall** in the tree. Hold **Ctrl** and click **Gate**. The order matters: first the part to keep, then the part to cut away.
3. Click **Part → Boolean → Cut**.
4. The box disappears and leaves an opening in the wall. A new object called **Cut** appears in the tree. Rename it **FrontWallWithGate**.

![The cut wall in the tree and the gate opening](images/ch06_castle_gate_cut.png){width=16cm}

![The castle with its gate](images/ch06_castle_gate.png){width=12cm}

### Stage 5: Battlements

![Edit → Duplicate Selection makes a copy](images/ch06_castle_duplicate_menu.png){width=8cm}

1. Click **Cube**. Set **Length 6**, **Width 6**, **Height 6**. Set the position to **x 8**, **y 0**, **z 25**. It sits on top of the front wall.
2. With the block selected, click **Edit → Duplicate Selection**. Move the copy to **x 22** (14 mm further).
3. Keep going: **x 36**, **x 50**, **x 64**, **x 78**, **x 92**. Now the front wall has seven blocks.

![Blocks along the top of every wall](images/ch06_castle_battlements_win.png){width=16cm}

4. Do the same on the other walls if you like:
   - Back wall: **y 94**, **z 25**, the same seven **x** numbers.
   - Left wall: **x 0**, **z 25**, and **y** = 8, 22, 36, 50, 64, 78, 92.
   - Right wall: **x 94**, **z 25**, and the same seven **y** numbers.

> **Tip:** This is a lot of blocks. Take a break after each wall. Save with **Ctrl + S** often.

### Stage 6: Look at it and save

![The castle from the front](images/ch06_castle_front.png){width=12cm}

1. Click **FRONT** on the navigation cube to see the castle straight on. Then press **0** to see it from the corner again.
2. Save your file: press **Ctrl + S**, type **castle**, click **Save**.

## 6.4 Color and Decorate Your Models (2 hr)

In Chapter 2 you gave each shape one colour. Now you will learn more: shiny materials, see-through parts, painting one face only, and little decorations. We decorate the castle. Open it first: **File → Open**, choose **castle**.

![The decorated castle](images/ch06_deco_finished.png){width=12cm}

### Ready-made materials

![View → Appearance opens this panel. Click the arrow next to Material](images/ch06_deco_appearance_panel.png){width=8cm}

1. Click **Roof1** in the tree.
2. Click the menu **View → Appearance…** (or right-click the roof and choose **Appearance**). The **Display Properties** panel opens on the left.
3. Under **Material**, click the small arrow. A list opens.

![The list of ready-made materials](images/ch06_deco_material_list.png){width=8cm}

4. Open **System → Appearance** and click **Gold**. The roof turns shiny gold.
5. Click **Close**.
6. Do the same for the other three roofs.

![Four shiny gold roofs](images/ch06_deco_gold_roofs.png){width=12cm}

> **Tip:** There is also **View → Material…**. That one is for a *real* material, such as steel or wood, which an engineer uses to work out weight. For colours, always use **Appearance**.

### Make your own colour and shine

![The Material window: colours, Shininess and Transparency](images/ch06_deco_custom_app.png){width=8cm}

1. Select a tower and open **View → Appearance…** again.
2. Next to **Custom appearance**, click **Appearance**. A small **Material** window opens.
3. **Diffuse color** is the main colour. Click the colour bar next to it and pick a colour.
4. **Shininess** makes it shiny like plastic (high number) or dull like stone (low number).
5. Click **Close**, and **Close** again.

### Make something see-through

![The front wall at 60 % transparency: you can see into the yard](images/ch06_deco_transparent.png){width=12cm}

1. Select the front wall (**FrontWallWithGate** in the tree).
2. Click the menu **View → Toggle Transparency**. The wall becomes see-through. Click it again to make it solid.
3. For an exact amount, open the **View** tab at the bottom of the Property view, find **Transparency** and type a number from **0** (solid) to **100** (invisible).

![The View tab of the Property view](images/ch06_deco_view_tab.png){width=6cm}

### Paint just one face

![View → Appearance per Face opens this panel](images/ch06_deco_perface.png){width=16cm}

A **face** is one flat or curved side of a shape. You can give one face its own colour.

1. Select the front wall.
2. Click **View → Appearance per Face**. A panel opens on the left.

![The Appearance per Face panel](images/ch06_deco_perface_panel.png){width=8cm}

3. In the 3D view, click the front side of the wall. Hold **Ctrl** to click more faces.
4. Click **Appearance**, pick a colour, then **Close**.
5. Click **OK**. Only the faces you chose have the new colour.

![The front of the wall painted blue](images/ch06_deco_face_done.png){width=12cm}

### Decorate and save

![The finished castle with grass, flags and a door](images/ch06_deco_finished.png){width=12cm}

Small extras make a model come alive.

1. **Grass:** a **Cube** with **Length 160**, **Width 160**, **Height 2**, at **x -30**, **y -30**, **z -2**. Make it green.
2. **Flag poles:** a **Cylinder** with **Radius 0.8**, **Height 14**, at **x 3**, **y 3**, **z 56** (the top of a roof). Copy it to the other three towers.
3. **Flags:** a **Cube** with **Length 10**, **Width 1**, **Height 6**, at **x 3**, **y 2.5**, **z 63**. Copy it to the other poles: keep **z 63**, use the pole's **x**, and make **y** half a millimetre less than the pole's (for example **x 97**, **y 96.5**). Make them blue and yellow.
4. **Door:** a **Cube** with **Length 18**, **Width 1**, **Height 15**, at **x 41**, **y -1.2**, **z 0**. Make it brown.
5. Change the roofs to red and blue if you like them better than gold.
6. Save your file: press **Ctrl + S**.

> **Make it yours:** decorate the pig or the spinning top the same way. Try a gold knob, or spots on the pig with **Appearance per Face**.

**Well done! You have finished Chapter 6.**

# Chapter 7: Saving and Sharing (4 Hours)

You have made many models. In this chapter you will learn to keep them safe, find them again, turn them into a file for a 3D printer, take nice pictures of them and show them to other people.

## 7.1 Saving Projects (1 hr)

![The File menu: Open, Save and Save As](images/ch07_file_menu_save.png){width=8cm}

A FreeCAD file ends in **.FCStd**. It keeps everything: every shape, every number and every colour. You can open it again tomorrow and change anything.

### Save file

![The Save As window. Type a name and click Save](images/ch07_saveas_dlg.png){width=12cm}

**The first time you save a model:**

1. Click **File → Save** (or press **Ctrl + S**).
2. A window opens. At the top, **Look in** shows the folder where the file will go. Your **Documents** folder is a good place.
3. Make a folder just for your models: click the **Create New Folder** button (the small folder with a star, at the top right of the window), type **My Models** and press **Enter**. Double-click the new folder to go into it.
4. Click in the **File name** box and type a short name, for example **my-castle**.
5. Click **Save**.
6. The name now shows on the tab under the 3D view.

**After that:** just press **Ctrl + S** now and then. FreeCAD saves to the same file without asking again.

**Save As:** click **File → Save As…** to keep a second copy with a new name, for example **my-castle-blue**. Your old file stays as it was.

> **Tip:** A small star (*) after the name on the tab means there are changes that are not saved yet. Press **Ctrl + S** and the star goes away.

> **Tip:** Use names that say what the model is, with no spaces: **pig**, **castle**, **spinning-top**. Then you can find them easily.

### Open file

![The Open window. Click the file, then click Open](images/ch07_open_dlg.png){width=12cm}

**From the File menu:**

1. Click **File → Open…** (or press **Ctrl + O**).
2. Go to your **My Models** folder. You see all your saved models.
3. Click a file once, for example **castle.FCStd**.
4. Click **Open**. The model opens in a new tab.

**Files you used lately:**

![File → Open Recent lists the last files you used](images/ch07_recent_menu_crop.png){width=10cm}

1. Click **File → Open Recent**.
2. Click the name of the file. It opens at once.

**From the Start page:**

![The Start page shows your recent files as little pictures](images/ch07_start_recent.png){width=16cm}

1. When FreeCAD starts, the Start page shows **Recent Files** with a small picture of each model.
2. Click a picture to open that model.

> **Tip:** To close a model, click the small **X** on its tab under the 3D view. If you forgot to save, FreeCAD asks you. Click **Save** to keep your changes.

**Practice:** open **pig**, **castle** and **spinning-top**. Close them all. Open the castle again with **Open Recent**.

## 7.2 Exporting Models (1 hr)

![File → Export… saves a copy for other programs](images/ch07_file_menu_export.png){width=8cm}

**Export** means saving a copy of your model in a different kind of file, so that other programs can use it. Your **.FCStd** file stays as it is.

We use the spinning top from Chapter 6. Open it: **File → Open**, choose **spinning-top**.

### STL export

![Choose STL Mesh, type a name and click Save](images/ch07_export_dlg.png){width=12cm}

**STL** is the file a 3D printer understands. It describes only the outside skin of the model, made of many small triangles.

1. In the tree, click **Fusion** (the joined spinning top). Only selected objects are exported.
2. Click **File → Export…** (or press **Ctrl + E**). The export window opens.
3. Next to **Files of type**, click the list and choose **STL Mesh (\*.stl \*.ast)**.
4. In **File name** type **spinning-top.stl**.
5. Click **Save**.

> **Tip:** If FreeCAD says nothing is selected, click your model in the tree first and try again.

**Look at your STL file:**

![The STL file opened in FreeCAD: made of small triangles](images/ch07_stl_imported.png){width=16cm}

1. Click **File → Open…**, choose **spinning-top.stl** and click **Open**.
2. It opens in a new tab. Now you can see the triangles.
3. An STL file cannot be changed the easy way. To change the top, always go back to the **.FCStd** file, change it, and export again.

![The spinning top as an STL: a skin of triangles](images/ch07_stl_view.png){width=10cm}

### For 3D printing

![Meshes → Analyze → Evaluate and repair mesh](images/ch07_mesh_eval_win.png){width=16cm}

A 3D printer needs **one solid object** with no holes in its skin. Remember these things:

1. **Join first.** If a model is made of many parts, select them all and use **Part → Boolean → Union** (as you did with the spinning top). Then export the one joined object. Loose parts that only touch can print badly.
2. **Size is in millimetres.** Your top is 50 mm wide. The printer program reads the same millimetres.
3. **A flat bottom helps.** The printer builds from the bottom up. The spinning top stands on a point, so the printer program may add small supports, or turn it upside down to print it on the flat disc.
4. **Not too thin.** Parts thinner than about 1 mm may break.

**Check the file (optional):**

![The Evaluate and repair mesh panel. Click Analyze next to each test](images/ch07_mesh_eval_panel.png){width=6cm}

1. Choose the **Mesh** workbench in the workbench list.
2. Click the STL model in the tree.
3. Click **Meshes → Analyze → Evaluate and repair mesh**. A panel opens on the right.
4. Click **Analyze** next to each test. **No defects** or **No information** in a line is fine.
5. Click **Close**.

> **Tip:** Do not own a 3D printer? Many libraries, schools and online print shops print STL files for a small price. You send them the STL file.

## 7.3 Taking Pictures of Models (1 hr)

![Tools → Save Image… with Extended open: size and background](images/ch07_saveimage_dlg.png){width=14cm}

A picture of your model is a normal image file (**.png**) that anyone can open on a computer, tablet or phone.

**Make the model look nice first:**

1. Press **0** for the corner view, or turn the model with the mouse until you like it.
2. Press **V**, then **F** so it fills the screen.
3. Click in an empty part of the 3D view so nothing is green (selected).

**Save the picture:**

1. Click **Tools → Save Image…**. A window opens.
2. Type a name in **File name**, for example **castle-picture.png**. Leave **Files of type** as **PNG**.
3. Click **Extended** at the bottom right. More choices open on the right side.
4. **Width** and **Height** set the size in pixels. Bigger numbers give a sharper picture. **1600** by **1200** is good.
5. **Background:** choose **White** for a clean picture, or **Current** to keep the FreeCAD background.
6. Click **Save**.

![Background "Current": the soft FreeCAD background](images/ch07_pic_current.png){width=10cm}

![Background "White": a clean picture, good for printing](images/ch07_pic_white.png){width=10cm}

> **Tip:** **Transparent** makes a picture with no background at all. It is useful to put the model on top of another picture.

**Practice:** take three pictures of your castle: one from the corner (**0**), one from the front (**1**) and one from the top (**2**).

## 7.4 Show Your Designs (1 hr)

![Three ways to share the same model: a picture, a 3D print file and a page on paper or PDF](images/ch07_share_ways.png){width=16cm}

Now you can share your work in three ways:

- **A picture (PNG):** for email, phone messages and photo albums (lesson 7.3).
- **An STL file:** to have the model 3D printed (lesson 7.2).
- **Paper or PDF:** to print on your home printer or keep as a document (below).

### Print on paper or save as PDF

![File → Print, Print Preview and Export PDF](images/ch07_file_menu_print.png){width=8cm}

1. Make the model look nice in the 3D view (press **0**, then **V, F**).
2. Click **File → Print Preview** to see how the page will look.

![The print preview: one page with your model](images/ch07_print_preview.png){width=12cm}

3. Close the preview. Click **File → Print** (or **Ctrl + P**), choose your printer and click **Print**.
4. To make a PDF file instead, click **File → Export PDF**, type a name such as **castle.pdf** and click **Save**. A PDF opens on any computer and can be sent by email.

### Share with family and friends

![Your models as pictures, ready to share](images/ch07_pic_white.png){width=10cm}

1. Attach your **.png** pictures or **.pdf** file to an email, like a holiday photo.
2. Send the **.FCStd** file to someone who also has FreeCAD. They can open it and change it.
3. Make a little gallery: print your best pictures and put them in a folder or on the fridge. Write the date and the model name under each one.
4. Ask people what they like and what you could add next. It gives you new ideas.

**Practice:** make a PDF of your pig and a picture of your spinning top. Send one of them to a friend or family member.

**Well done! You have finished Chapter 7.**

# Chapter 8: Challenge Projects (6 Hours)

These are the two biggest projects in the workbook. They use everything you have learned: shapes, sizes, Placement, copies, Union and Cut, colours and saving. Take them slowly. Save after every stage, and take a break whenever you like.

We use the **Part** workbench. Remember:

- **Make a shape:** click its button, or use **Part → Primitives**.
- **Move or turn it:** **Edit → Placement…**, type the numbers, click **OK**.
- **Join shapes:** select them with **Ctrl**, then **Part → Boolean → Union**.
- **Cut a shape:** select the part to keep, then **Ctrl**-click the part to cut away, then **Part → Boolean → Cut**.

## 8.1 Design Your Dream House (3 hr)

We will build a house with real walls, a door, windows, a sloping roof and a chimney, standing in a garden.

![The finished dream house](images/ch08_house_finished.png){width=12cm}

### Stage 1: The big box

![Click Cube and make it 80 × 60 × 40](images/ch08_house_box.png){width=16cm}

1. Click **File → New**. Choose the **Part** workbench.
2. Click **Cube**. Set **Length 80**, **Width 60**, **Height 40**.
3. Rename it **HouseBox**.

![The size of the house box](images/ch08_house_box_props.png){width=7cm}

### Stage 2: Make it hollow

![A smaller box inside the big one (shown see-through)](images/ch08_house_inside_box.png){width=12cm}

A real house is empty inside. We cut a smaller box out of the middle. What is left are the walls and the floor.

1. Click **Cube**. Set **Length 74**, **Width 54**, **Height 40**.
2. Set its position to **x 3**, **y 3**, **z 3**. It is 3 mm smaller on every side, and it starts 3 mm up so a floor stays.
3. Rename it **Inside**.
4. Click **HouseBox** in the tree. Hold **Ctrl** and click **Inside**.
5. Click **Part → Boolean → Cut**. Rename the result **Walls**.

![Walls 3 mm thick, with a floor and an open top](images/ch08_house_walls.png){width=12cm}

### Stage 3: Boxes for the door and windows

![Blue boxes where the door and windows will be (shown see-through)](images/ch08_house_openings.png){width=12cm}

We make a box for each hole. Each box pokes through a wall.

1. **Door:** a **Cube** with **Length 16**, **Width 9**, **Height 26**, at **x 32**, **y -3**, **z 3**. Rename it **Door**.
2. **Front windows:** two **Cubes** with **Length 14**, **Width 9**, **Height 12**, at **x 9, y -3, z 16** and **x 57, y -3, z 16**.
3. **Side windows:** two **Cubes** with **Length 9**, **Width 14**, **Height 12**, at **x -3, y 23, z 16** and **x 74, y 23, z 16**.

![The five boxes joined into one object called Openings](images/ch08_house_openings_union.png){width=16cm}

4. Click **Door** in the tree. Hold **Ctrl** and click the four window boxes.
5. Click **Part → Boolean → Union**. Rename the result **Openings**.

> **Tip:** Joining the five boxes first means we only need one Cut in the next stage.

### Stage 4: Cut the door and windows

![After Cut: the walls have a door and four windows](images/ch08_house_cut.png){width=16cm}

1. Click **Walls** in the tree. Hold **Ctrl** and click **Openings**.
2. Click **Part → Boolean → Cut**.
3. Rename the result **House**.

![The house with its openings](images/ch08_house_cut_view.png){width=12cm}

### Stage 5: The roof

![Part → Primitive with Wedge chosen and the roof numbers typed in](images/ch08_house_wedge_panel.png){width=8cm}

The roof is a **Wedge**. A wedge is a box whose top can be squeezed together. If you squeeze the top to a line, you get a roof shape. The Wedge is not on the toolbar, so we use the Primitives panel.

1. Click **Part → Primitive**. A panel opens on the left.
2. In the list at the top, choose **Wedge**.
3. Type these numbers. Each line has two boxes, min (left) and max (right):
   - **X min/max:** **-5** and **85**
   - **Y min/max:** **0** and **25**
   - **Z min/max:** **-65** and **5**
   - **X2 min/max:** **40** and **40**
   - **Z2 min/max:** **-65** and **5**
4. Click **Create**, then **Close**. Rename the new object **Roof**.

![The new wedge stands on its side, below the house. That is normal](images/ch08_house_roof_default.png){width=16cm}

5. The wedge is standing the wrong way. Click **Roof**, then **Edit → Placement…**.
6. Under **Translation** type **x 0**, **y 0**, **z 40**. Under **Rotation** type the **Axis** **1**, **0**, **0** and the **Angle** **90**.
7. Click **OK**. The roof sits on top of the walls.

![The roof in place](images/ch08_house_roof.png){width=16cm}

![A roof with a little overhang on every side](images/ch08_house_roof_view.png){width=12cm}

> **Tip:** Why these numbers? The roof is 90 mm long (from -5 to 85), a bit longer than the 80 mm house, so it hangs over. **Y 25** is how high the roof is. **X2 40 and 40** squeezes the top to a line in the middle of the house.

### Stage 6: Chimney, details and save

![The finished house from the front](images/ch08_house_front.png){width=12cm}

1. **Chimney:** a **Cube** with **Length 8**, **Width 8**, **Height 22**, at **x 58**, **y 35**, **z 45**.
2. **Front door:** a **Cube** with **Length 16**, **Width 1**, **Height 26**, at **x 32**, **y 0.5**, **z 3**. Make it brown.
3. **Glass:** thin **Cubes** in the windows, light blue and half see-through (**Transparency 50**):
   - **Length 14**, **Width 1**, **Height 12** at **x 9, y 1, z 16** and **x 57, y 1, z 16**.
   - **Length 1**, **Width 14**, **Height 12** at **x 1, y 23, z 16** and **x 78, y 23, z 16**.
4. **Garden:** a **Cube** with **Length 140**, **Width 120**, **Height 2**, at **x -30**, **y -40**, **z -2**. Make it green.
5. **Path:** a **Cube** with **Length 16**, **Width 40**, **Height 0.5**, at **x 32**, **y -40**, **z 0**. Make it grey.
6. **Two trees:** a **Cylinder** trunk (**Radius 2**, **Height 12**) and a **Sphere** top (**Radius 9**) for each. Put them at **x -15, y -20** and **x 95, y -20**; the trunks at **z 0**, the green balls at **z 18**.
7. **Colours:** cream walls, a red roof and chimney.
8. Save your file: press **Ctrl + S**, type **dream-house**, click **Save**.

> **Make it yours:** it is *your* dream house. Make it longer, add a second chimney, a garage (a smaller box with a big opening), or a pond (a flat blue cylinder) in the garden.

## 8.2 Final Project: Build a Small Toy City (3 hr)

For the final project you will build a little town: roads, eight houses, trees and cars. You will learn one new trick: **Simple Copy**, which turns a joined model into one easy object you can copy around.

![The finished toy city](images/ch08_city_finished.png){width=12cm}

### Stage 1: Ground and roads

![The ground and two roads](images/ch08_city_roads_win.png){width=16cm}

1. Click **File → New**. Choose the **Part** workbench.
2. **Ground:** a **Cube** with **Length 300**, **Width 200**, **Height 2**, at **x 0**, **y 0**, **z -2**. Make it green.
3. **Long road:** a **Cube** with **Length 300**, **Width 30**, **Height 1**, at **x 0**, **y 85**, **z 0**. Make it dark grey.
4. **Cross road:** a **Cube** with **Length 30**, **Width 200**, **Height 1**, at **x 135**, **y 0**, **z 0**. Dark grey too.
5. **White lines:** a **Cube** with **Length 14**, **Width 2**, **Height 0.4**, at **x 8**, **y 99**, **z 1**. Make it white. Copy it with **Edit → Duplicate Selection** and move the copies to **x 41**, **74**, **107**, **173**, **206**, **239** and **272** (keep **y 99**, **z 1**).

![Roads with white lines](images/ch08_city_roads.png){width=12cm}

### Stage 2: The first house

![The first little house at the corner](images/ch08_city_first_house.png){width=12cm}

1. **House body:** a **Cube** with **Length 30**, **Width 25**, **Height 20**, at **x 20**, **y 30**, **z 0**. Make it cream.
2. **Roof:** click **Part → Primitive**, choose **Wedge**, and type:
   - **X min/max:** **-3** and **33**
   - **Y min/max:** **0** and **12**
   - **Z min/max:** **-28** and **3**
   - **X2 min/max:** **15** and **15**
   - **Z2 min/max:** **-28** and **3**

   Click **Create** and **Close**. Then **Edit → Placement…**: **x 20**, **y 30**, **z 20**, Axis **1**, **0**, **0**, Angle **90**. Click **OK**. Make it red.
3. **Door:** a **Cube** with **Length 6**, **Width 1**, **Height 10**, at **x 32**, **y 29.5**, **z 0**. Make it brown.

![Body, roof and door joined into one object called Fusion](images/ch08_city_house_union.png){width=16cm}

4. Select the body, the roof and the door (**Ctrl**-click). Click **Part → Boolean → Union**.
5. Rename the result **House**. Each part keeps its own colour.

### Stage 3: Copy the house with Simple Copy

![Part → Copy → Simple Copy](images/ch08_city_simplecopy_menu.png){width=10cm}

**Simple Copy** makes a new, single object that looks exactly like the House. It is the easiest way to copy a joined model.

1. Click **House** in the tree.
2. Click **Part → Copy → Simple Copy**. A copy appears in the tree. It sits in exactly the same place as the House, so you cannot see it yet.
3. Click the copy, open **Placement** in the Property view (or **Edit → Placement…**), and type **x 50**, **y 0**. It moves next to the first house.

![The copy, moved to its new place](images/ch08_city_houses_win.png){width=16cm}

4. Make six more Simple Copies of **House**. Type these positions, one for each copy:
   - **x 170, y 0** and **x 220, y 0** (the other side of the cross road)
   - **x 0, y 110**, **x 50, y 110**, **x 170, y 110** and **x 220, y 110** (across the long road)
5. Give some copies a new wall colour: right-click, **Appearance**.

![Eight houses along the roads](images/ch08_city_houses.png){width=12cm}

> **Tip:** The numbers you type for a copy say how far it moves from the first house: **x 50** is 50 mm to the right, **y 110** is 110 mm further back.

### Stage 4: Trees

![Two kinds of tree: a pine and a round tree](images/ch08_city_tree_pair.png){width=12cm}

1. **Pine tree:** a **Cylinder** trunk with **Radius 2**, **Height 8**, at **x 115**, **y 20**, **z 0**. On top, a **Cone** with **Radius1 8**, **Radius2 0**, **Height 18**, at **x 115**, **y 20**, **z 8**. Make the trunk brown and the cone dark green.
2. **Round tree:** the same trunk at **x 115**, **y 55**, **z 0**. On top, a **Sphere** with **Radius 7** at **x 115**, **y 55**, **z 13**. Make it green.
3. Copy trees around the town. Change only the **x** and **y** numbers. Good places: **x 170, y 20**, **x 170, y 60**, **x 10, y 15**, **x 285, y 15**, **x 115, y 130**, **x 170, y 125**, **x 115, y 180**, **x 170, y 185**, **x 285, y 185**, **x 10, y 185**.

![Trees all over town](images/ch08_city_trees.png){width=12cm}

### Stage 5: Cars

![The car parts. One wheel is selected](images/ch08_city_car_win.png){width=16cm}

1. **Car body:** a **Cube** with **Length 24**, **Width 12**, **Height 6**, at **x 0**, **y 0**, **z 3**.
2. **Cabin:** a **Cube** with **Length 12**, **Width 10**, **Height 5**, at **x 5**, **y 1**, **z 9**. Make both red.
3. **Wheels:** a **Cylinder** with **Radius 3**, **Height 2**. With **Edit → Placement…** put it at **x 5**, **y 0**, **z 3**, Axis **1**, **0**, **0**, Angle **90**. Make it black. Copy it three times, to **x 19, y 0**, **x 5, y 14** and **x 19, y 14** (keep **z 3** and the same rotation).

![A little red car](images/ch08_city_car.png){width=10cm}

4. Select the body, the cabin and the four wheels. Click **Part → Boolean → Union**. Rename it **Car**.
5. Move the car onto the road: **Edit → Placement…**, **x 40**, **y 90**, **z 1**.
6. Make two more cars with **Part → Copy → Simple Copy**:
   - A blue car at **x 200**, **y 104**, **z 1**.
   - A yellow car on the cross road at **x 146**, **y 150**, **z 1**, turned with Axis **0**, **0**, **1** and Angle **90**.

### Stage 6: Look at your town and save

![Your town seen from the top (press 2)](images/ch08_city_top.png){width=12cm}

1. Press **0** for the corner view and **2** for the top view. Press **V, F** to fit it all on the screen.
2. Save your file: press **Ctrl + S**, type **toy-city**, click **Save**.
3. Take a picture of your town with **Tools → Save Image…** (Chapter 7) and show it to someone.

![The finished toy city](images/ch08_city_finished.png){width=12cm}

> **Make it yours:** add a park with a pond, a school (a long house), a church tower (a tall box with a cone roof), or a bridge. Your town can grow as big as you like.

**Well done! You have finished Chapter 8.**

**Congratulations!**

You have finished the whole workbook. Think back to Chapter 1: you learned to click, drag and open FreeCAD. Now you can build toys, animals, a castle, a house and a whole town, paint them, save them, print them and share them.

Keep going. Build something small every week. Open your old models and improve them. When you get stuck, go back to the chapter that covers it, or look at the FreeCAD help at **wiki.freecad.org**.

Be proud of yourself. You are a 3D designer now.

