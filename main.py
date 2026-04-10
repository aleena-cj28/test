
from datetime import datetime

def display():
    print("...............................")
    print("1. Add note")
    print("2. View note")
    print("3. Search note")
    print("4. Delete note")
    print("5. Exit")


def add_note(notes):
    title=input("Enter the Title :")
    content=input("Enter the note content  :")
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    note= {"title":title,"content":content,"date":current_time}

    notes.append(note)
    print("Note Added")

def view_note(notes):
    if not notes:
        print("\nNo notes found.")
        return

    print("\n--- Your Notes ---")
    index=1
    for  note in notes:
        print(index,"." + "Title: "+ str(note['title']) + "|  Date : " + str(note['date']))
        print("Content: " + note['content'] )

        index += 1


def search_note(notes):
    if not notes:
        print("\nNothing to search.")
        return
    s = input("Enter title to search for: ")

    for note in notes:
        if s in note['title'].lower():
            print("\nMatch found:  " + str(note['date']) + " | Title : " + str(note['title']) + " | Content : " + str(note['content']))

        else:
            print("No matching notes found.")


def delete_note(notes):
    try:
        removel_index=int(input("Enter the removed index number  : "))
        removed_note = notes.pop(removel_index - 1)
        print("Successfully removed:", removed_note.get('title'))
    except Exception:
        print("Error: ❌ Invalid note number.\n Enter the INDEX NUMBER")


def main():
    notess = []
    while True:

        display()
        choice=input("select one option : ")
        if choice=='1':
            add_note(notess)
        elif choice=='2':
            view_note(notess)
        elif choice=='3':
            search_note(notess)
        elif choice=='4':
            delete_note(notess)
        elif choice=='5':
            print("Bye Byeeee")
            break
        else:
            print("invalid choice")

if __name__ == "__main__":
    main()
