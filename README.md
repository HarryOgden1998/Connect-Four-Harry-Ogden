# Connect-Four-Harry-Ogden

Technology Choices -----------------------------------------------------------------------------

My priority when deciding which programming language to use was simplicity and ease of use. I wanted to be able to get started programming the logic for the game as soon as possible, without having to worry about complicated setup or syntax that might slow me down. At the same time I wanted to choose a language that provided a simple GUI framework, in the case that I got to that point in the task. 

My first consideration was Python. While I have less recent experience with the language I knew it was lightweight, readable, would be simple to setup and allow for quick prototyping and iteration. I also knew that the Pygame API would be a suitable and simple solution for creating a interactable UI. While I considered that it would be harder to solve bugs with Python this seemed to be a suitable trade-off since the logic was expected to be relatively uncomplicated.

I also considered Lua which I expected would be similarly quick to iterate with. Additionally the Love2D framework seemed like it would be an accessible option for developing the user interface.

I also briefly considered using Java or C++ but I felt these would involve unccessary complexity compared to the requirements of the task. I knew that I wouldn't require any kind of OOP and I didn't expect to need the advantages that these langauges bring in terms of performance & memory management.

In the end I decided to use Python as it seemed like it would be the quickest option for getting code to screen with suitable options to extend the application if time allowed.

How to run -------------------------------------------------------------------------------------

1. Ensure Python 3.12 is installed on the machine.
2. In the command line console, navigate to the directory where the "main.py" script is contained.
3. Run the script with 3 additional arguments corresponding to:
        - Number of Grid Rows
        - Number of Grid Columns
        - Number of adjacent tokens required to win
    e.g. "python main.py 5 5 3"