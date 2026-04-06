import gradio as gr

def bubble_sort_visualizer(input_string):
    # Handle empty input
    if not input_string.strip():
        return "Error: Please enter a list of items to sort."
    
    # Process the input into a list, stripping extra whitespace
    arr = [item.strip() for item in input_string.split(",")]
    n = len(arr)
    
    # Edge case: only one item
    if n <= 1:
        return f"Array is already sorted: {arr}"

    output_log = f"Initial Array: {arr}\n"
    output_log += "-" * 40 + "\n"
    
    swap_count = 0
    
    # Bubble Sort Algorithm
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Compare adjacent elements
            if arr[j] > arr[j + 1]:
                # Swap them if they are in the wrong order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                swap_count += 1
                
                # Record the step
                output_log += f"Step {swap_count}: Swapped '{arr[j+1]}' and '{arr[j]}'\n"
                output_log += f"Current State: {arr}\n\n"
                
        # If no two elements were swapped in the inner loop, array is sorted
        if not swapped:
            break
            
    output_log += "-" * 40 + "\n"
    output_log += f"Final Sorted Array: {arr}\n"
    output_log += f"Total Swaps: {swap_count}"
    
    return output_log

# Build the Gradio UI
with gr.Blocks(theme=gr.themes.Soft()) as app:
    gr.Markdown("# Bubble Sort Step-by-Step Visualizer")
    gr.Markdown("Enter a comma-separated list of items (words or numbers). The app will show you exactly how Bubble Sort organizes them.")
    
    with gr.Row():
        with gr.Column():
            user_input = gr.Textbox(
                label="Input List (Comma-separated)", 
                value="Choose your own values",
                placeholder="e.g., 5, 2, 9, 1, 5, 6"
            )
            sort_btn = gr.Button("Sort Items")
            
        with gr.Column():
            result_output = gr.Textbox(label="Algorithm Steps", lines=15)
            
    sort_btn.click(fn=bubble_sort_visualizer, inputs=user_input, outputs=result_output)

if __name__ == "__main__":
    app.launch()
