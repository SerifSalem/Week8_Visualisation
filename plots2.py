import matplotlib.pyplot as plt

def small():
    # Plot a small square using a red dotted line and circle markers.
    # Coordinates that form a small square
    x = [3, 3, 4, 4, 3]
    y = [3, 4, 4, 3, 3]
    # 'r:o' means: red colour (r), dotted line (:), circle markers (o)
    plt.plot(x, y, 'r:o')

def medium():
    # Plot a medium square using a green dashed line and square markers.
    x = [2, 2, 5, 5, 2]
    y = [2, 5, 5, 2, 2]
    # 'g--s' means: green (g), dashed line (--), square markers (s)
    plt.plot(x, y, 'g--s')

def large():
    # Plot a large square using a blue solid line and pentagon markers.
    x = [1, 1, 6, 6, 1]
    y = [1, 6, 6, 1, 1]
    # 'b-p' means: blue (b), solid line (-), pentagon markers (p)
    plt.plot(x, y, 'b-p')

def run_task2():
    small()
    medium()
    large()
    # Show the combined plot
    plt.show()

if __name__ == "__main__":
    run_task2()
