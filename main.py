import tkinter as tk

root = tk.Tk()
root.title("Smart Calculator")
root.geometry("300x350")
root.resizable(False, False)

display = tk.Entry(root, font=("Arial", 20), justify="right", bd=10, width=17)
display.grid(row=0, column=0, columnspan=4, sticky="ew", padx=10, pady=10)

def button_click(btn_text):
  if btn_text == "C":
    display.delete(0, tk.END)

  elif btn_text == "=":
    try:
      expression = display.get()
      result = eval(expression)

      display.delete(0, tk.END)
      display.insert(tk.END, str(result))
    except:
      display.delete(0, tk.END)
      display.insert(tk.END, "Error")

  else:
    display.insert(tk.END, btn_text)

buttons = [
  ['7','8','9','/'],
  ['4','5','6','*'],
  ['1','2','3','-'],
  ['C','0','=','+']
]

for r in range(4):
  for c in range(4):
    btn = tk.Button(root, text = buttons[r][c], font = ("Arial",15),bd=5, 
                   command=lambda btn_text=buttons[r][c]: 
                   button_click(btn_text))

    btn.grid(row=r+1, column=c,sticky="nsew", padx=5, pady=5)



root.mainloop()