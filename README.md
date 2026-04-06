# Algorithm Name: 
Bubble sort

## Demo video/gif/screenshot of test
![app Demo](121demo.mov)
## Problem Breakdown & Computational Thinking (You can add a flowchart , write the four pillars of computational thinking briefly in bullets, etc.)
Decomposition: The problem of sorting a large list is broken down into multiple smaller passes through the array. Each pass is further broken down into individual, step-by-step comparisions of just two adjacent elements at a time. 

Pattern recognition: Pattern in this program is simple and straight forward: it repeatedly compares 2 elements adjacent to each other and swapping them based on its size, pushing the largest unsorted element to the correct position.

Abstraction: The user interface "gradio", hides the bulk of the underlying mechanics of the code, such as the nested for loops, array indexes etc. which results in the user only being presented the logic of the items that were swapped and list. 

Algorithm Design: The solution uses a nested loop. THe outer loop ensures enough passes are made to sort the entire list, while the inner loop excecutes the pairwise comparisons and swaps. An optimization flag (swapped = false) is designed into the logic to stop the algorithm early if a pass occurs without any swaps, proving the list is fully sorted. 

## Steps to Run
click on the hugging face link. 
to run locally: 
ensure to have python 3 installed. 
download the app.py and and requirements.txt files from this repository 
open your terminal or command prompt in the folder containing these files. 
install the required UI library by running 
start the application by running python3 app.py 
open your web browser and go to the local URL provided in the terminal 

## Hugging Face Link
https://huggingface.co/spaces/aydenlaw013/121FinalProject/tree/main
## Author & Acknowledgment
Author: ayden 
Web deployment and hosting provided by hugging face spaces. 
built using gradio python library for the interactive user interface 
