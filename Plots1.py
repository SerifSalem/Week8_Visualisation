import matplotlib.pyplot as plt

def display_line(x, y):
    # Display a simple line plot for the given x and y lists.
    plt.plot(x, y)        # Draw a basic line plot
    plt.show()            # Render the plot window

def run_task1():
    # Task 1 entry: create sample x and y data then plot it.
    print("Running...")
    # Define the x-values and y-values (y is squares of x)
    x_values = [1, 2, 3, 4, 5]
    y_values = [1, 4, 9, 16, 25]
    # Plot the data
    display_line(x_values, y_values)

if __name__ == "__main__":
    run_task1()
