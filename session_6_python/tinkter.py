from utlis import save_pets
from utlis import load_pets
from pet_model import Pet
import tkinter as tk

pet = None
pets = []
selected_pet = None

def create_pet():
  global pet
  name = name_pet.get()
  species = species_pet.get()
  pet = Pet(name, species)
  pets.append(pet)
  pet_listbox.insert(tk.END,pet.name)
  name_pet.delete(0,tk.END)
  species_pet.delete(0,tk.END)


  status1_label.config(text=pet.get_status())
  status2_label.config(text= f"{name} the {species} is created")

def select_pet(event):
  global selected_pet
  selection = pet_listbox.curselection()
  if selection:
    index = selection[0]
    selected_pet = pets[index]
    status_label.config(text= f"{selected_pet.name} the {selected_pet.species} is selected ")
    status1_label.config(text = selected_pet.get_status())
def feed_pet():
  if pet:
    pet.feed()
    status1_label.config(text=pet.get_status())


def play_pet():
  if pet:
    pet.play()
    status1_label.config(text=pet.get_status())

def rest_pet():
  if pet:
    pet.rest()
    status1_label.config(text=pet.get_status())


def save_to_file():
    save_pets("pet_file.txt",pets)
    status1_label.config(text= "Pets are saved in file")



def load_from_file():
  global pet, pets
  pets.clear()
  pet_listbox.delete(0, tk.END)
  loaded = load_pets("pet_file.txt")
  pets.extend(loaded)
  status1_label.config(text= "Pets are saved in List box")
  print(pets)
  for pet in pets:
     pet_listbox.insert(tk.END, pet.name)



window = tk.Tk()
window.title("Pet Game")
window.geometry("500x350")

label = tk.Label(window, text="Welcome to Pet game!", font = ("Ariel", 16))
label.pack(pady=20)

name_Lable = tk.Label(window, text = "Pet Name:")
name_Lable.pack()
name_pet = tk.Entry(window)
name_pet.pack()

species_Lable = tk.Label(window, text = "Pet's Species:")
species_Lable.pack()
species_pet = tk.Entry(window)
species_pet.pack()

tk.Button(window, text = "Create Pet", command = create_pet).pack()


pet_listbox = tk.Listbox(window)
pet_listbox.pack()
pet_listbox.bind("<<ListboxSelect>>",select_pet)

select_button = tk.Button(window, text = "Select Pet", command = select_pet)
select_button.pack()


status1_label = tk.Label(window, text="No pets created yet")
status1_label.pack()

status_label = tk.Label(window, text="")
status_label.pack()

feed_button = tk.Button(window, text= "feed", command=feed_pet)
feed_button.pack()
play_button = tk.Button(window, text= "play", command=play_pet)
play_button.pack()
rest_button = tk.Button(window, text= "rest", command=rest_pet)
rest_button.pack()




status2_label = tk.Label(window, text="")
status2_label.pack()


save_button = tk.Button(window, text="Save Pets", command= save_to_file)
save_button.pack()
load_button = tk.Button(window, text="Load Pets", command= load_from_file)
load_button.pack()




window.mainloop() 
#yes you are