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
