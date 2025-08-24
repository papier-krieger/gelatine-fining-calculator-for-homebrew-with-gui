import tkinter as tk
# from tkinter import ttk 
import ttkbootstrap as ttk # Takes all ttk-widgets and adds more styling options, therefore the tkk import is redundant


# root = tk.Tk()
root = ttk.Window(themename='darkly')
# root = ttk.Window(themename='journal')
root.title('Gelatine Fining Calculator')
root.geometry('400x150')

# Functions

def do_work():
    try:
        beer = float(entry_string.get())
        gelatine = 0.27 * beer
        water = 7 * beer
        result = f'-->  {gelatine:.0f}g [Gelatine] in {water:.0f}ml [Water]'
        output_string.set(result)
    except:
        output_string.set('ERROR')

def clear_entry(whatever):
    entry_string.set('')


# tk-Variables
entry_string = tk.StringVar(value='20')
output_string = tk.StringVar()




# input field
input_frame = ttk.Frame(master=root)
descripter_label = ttk.Label(master=input_frame, text = 'Liter [Beer]:', font='Calibri 11')
entry = ttk.Entry(master=input_frame, textvariable=entry_string, justify='center', width=4)
button_convert = ttk.Button(master=input_frame, text='Calculate', command= do_work)

# bind left-click event to clear_entry function 
entry.bind('<Button-1>', clear_entry)
input_frame.pack(pady=30)
descripter_label.pack(side='left')
entry.pack(side='left', padx=10)
button_convert.pack(side='left', padx=5)


# output
output_label = ttk.Label(master=root, font='Calibri 11', textvariable=output_string)
output_label.pack()


# for item in entry.keys():
    # print(item, ':', entry[item])




root.mainloop()