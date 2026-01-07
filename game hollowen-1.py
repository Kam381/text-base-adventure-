import os
os.system('clear')
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pause(seconds):
    time.sleep(seconds)

def intro():
    clear_screen()
    print("-" * 50 + "\n")
    print("Try to escape the hanted house with your life")
    print("-" * 50 + "\n")
    print("""
    A late Halloween night, you find yourself on a porch in front of a huge door.
    Once you open it and walk in, the door disappears into dust.
    Youve got to get out of here! A voice says:
    "Pick which way to go — pick wisely!"

    On the left of the room, you see a guest room wide open — it gives you chills.
    On the right, there's a large bookshelf. Which way will you go?
    """)
    choice = input("Do you go 'left' or 'right'? ").lower()
    if choice == 'left':
        guest_room()
    elif choice == 'right':
        secret_passage()
    else:
        print("Invalid choice. Try again.")
        intro()

def secret_passage():
    clear_screen()
    print("-" * 50 + "\n")
    print("🚪 SECRET PASSAGE")
    print("-" * 50 + "\n")
    print("You walk over to the bookshelf and see a book out of place. You pull it — and the shelf slides open, revealing a secret passage!")
    pause(3)
    print("To the right is a slide; to the left, a tall door.")
    pause(3)

    choice = input("Do you go to the 'tall door' or the 'slide'? ").lower()
    if choice == 'tall door':
        master_bedroom()
    elif choice == 'slide':
        die("you slide down in to a dark room. your stuck in that room forever")
    else:
        print("Invalid choice. Try again.")
        secret_passage()

def master_bedroom():
    clear_screen()
    print("-" * 50 + "\n")
    print("🛏️master bedroom")
    
    print("-" * 50 + "\n")
    print("You go through the tall door and find yourself in a huge master bedroom.")
    pause(3)
    ("Theres an open doorway and strange objects scattered around. What do you do?")
    pause(3)
    choice = input("Do you 'walk out' or 'look around'? ")
    if choice == 'walk out':
        die("you walk out the room then you steps on something and you fall to your death")
    elif choice == 'look around':
        win("You find a key in a basket you take it walk to the frount door and you esacpe")
    else:
        print("Invalid choice. Try again.")
        master_bedroom()

def guest_room():
    clear_screen()
    print("-" * 50)
    print("GUEST ROOM")
    print("-" * 50)
    print("""
You walk into the guest room. You see a huge painting and a mirror.
The mirror looks... off somehow.
What do you do?
""")

    choice = input("Do you look at the 'mirror' or the 'painting'? ").lower().strip()

    if choice == 'mirror':
        die("You looked in the mirror. You see something—it pulls you in, and you black out.")
    elif choice == 'painting':
        master_bedroom()
    else:
        print("Invalid choice. Try again.\n")
        guest_room()

     
        

def win():
    clear_screen()
    print("-" * 50 + "\n")
    print("YOU WIN ")
    print("-" * 50 + "\n")
    print("You've escaped the haunted house for now!")
    print("Do you want to play agian")
    play_again()
     
def die(reason):
    clear_screen()
    print("-" * 50 + "\n")
    print("❌GAME OVER❌"+ reason)
    print("-" * 50 + "\n")
    pause(4)
    print("You died in the haunted house, never to be seen again!")
    print("do you want to play agian")
    play_again()
     
def play_again():
    choice = input("\nDo you want to play again? (yes/no): ").lower()
    if choice == 'yes':
        intro()
    else:
        print("Thanks for playing! Goodbye.")

# Start the game
intro()