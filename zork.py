# Simplified ZORK Game
# Map: As in rooms.png

import random

class Box:
    def __init__(self, material):
        self.material = material            # Golden or Silver (can be many more in the future)
        self.has_key = False
        self.is_open = False 
        self.sealed = False     # Locks permamently if the any other box is opened

    def __str__(self):
        return f"{self.material} box"

    def open(self):
        if self.sealed:
            return False, f"{self.__str__()} is sealed and cannot bbe opened"
        else:
            self.is_open = True
            return True, f"{self.__str__()} opened"

    def get_key(self):
        if not self.is_open:
            return False, f"{self.__str__()} is not opened"
        elif self.sealed:
            return False, f"{self.__str__()} has not the key"
        else:
            self.has_key = False
            return True, "Key is yours"

    def seal(self):
        self.sealed = True



class Riddle:
    def __init__(self, question, answers):
        self.question = question
        self.answers = [a.lower() for a in answers]

    def check(self, reply):
        reply = reply.lower().strip()
        return reply in self.answers 


class Dragon:
    RIDDLES = [
        Riddle("What has to be broken before you can use it?", ["egg"]),
        Riddle("What has keys but can't open locks?", ["piano", "keyboard"]),
        Riddle("What gets wetter the more it dries?", ["towel"]),
        Riddle("What has hands but cannot clap?", ["clock", "watch"]),
        Riddle("What can you catch but not throw?", ["cold", "a cold"]),
    ]

    def __init__(self, key_box):
        self.key_box = key_box
        self.riddle = random.choice(self.RIDDLES)
        self.silent = False         # Becomes true after a wrong reply 
        self.replied = False        # Becomes true after a correct reply, when dragon replied to the user

    def respond(self):
        if self.silent:
            return "Dragon will not respond to you any more"
        if self.replied:
            return f"Dragon says: \"I already told you, the key is in the {self.key_box}.\""
        return "Dragon says you need to answer a question to tell you where the key is."

    def ask(self):
        if self.silent or self.replied:
            return self.respond()
        return f"Dragon asks \"{self.riddle.question}\""

    def answer(self, reply):
        if self.riddle.check(reply):
            self.replied = True
            return f"Dragon says \"correct\", the key is in the {self.key_box}."
        else:
            self.silent = True
            return "Dragon says \"wrong\". The dragon will not answer any more."


class ExitDoor:
    def __init__(self):
        self.locked = True 

    def unlock(self):
        self.locked = False 


class Door:
    def __init__(self, direction, destination_room):
        self.direction = direction
        self.room = destination_room


class Room:
    def __init__(self, color):
        self.color = color 
        self.doors = {} 
        self.exit = None 
        self.boxes = [] 
        self.dragon = None 

    def add_door(self, direction, destination_room):
        self.doors[direction] = Door(direction, destination_room)

    def describe(self):
        txt = f"You are in the {self.color} room. There are: "
        for door in self.doors: 
            txt += f"Door to {door}. "
        if self.exit:
            txt += "Exit door. "
        for box in self.boxes:
            txt += f"A {box.material} box. "
        if self.dragon:
            txt += "A dragon. "
        return txt

    def __str__(self):
        return self.describe()


class Player:
    def __init__(self, start_room):
        self.room = start_room
        self.has_key = False


class Game:
    ROOMS = ["Green", "Yellow", "Red", "Blue", "White"]
    DOORS = [["Green", "west", "Red"], ["Red", "east", "Green"], ["Red", "north", "Yellow"], 
             ["Yellow", "south", "Red"], ["Yellow", "north", "Blue"], ["Blue", "south", "Yellow"], 
             ["Blue", "east", "White"], ["White", "west", "Blue"]]

    def __init__(self):
        self.rooms = {name: Room(name) for name in self.ROOMS}
        self.player = None 
        self.boxes = [Box("Silver"), Box("Gold")]
        self.key_box = None
        self.game_over = False 
        self.setup()

    def random_room(self):
        color = random.choice(self.ROOMS)
        return self.rooms[color]

    def setup(self):
        # Add doors
        r = self.rooms
        for door in self.DOORS:
            r[door[0]].add_door(door[1], r[door[2]])
        # Place items
        self.random_room().boxes.append(self.boxes[0])
        self.random_room().boxes.append(self.boxes[1])
        kbox = random.choice(self.boxes)
        kbox.has_key = True 
        self.random_room().dragon = Dragon(kbox)
        self.key_box = kbox
        r["Green"].exit = ExitDoor()
        self.player = Player(self.random_room())

    def go(self, direction):
        room = self.player.room
        if direction not in room.doors:
            return f"There is no door {direction}. "
        self.player.room = room.doors[direction].room
        return self.player.room.describe()

    def ask_dragon(self, command):
        if self.player.room.dragon:
            if command == "where is the key":
                return self.player.room.dragon.respond()
            elif command == "ask me":  
                if not self.player.room.dragon.silent:
                    print(self.player.room.dragon.ask())
                    reply = input("Reply: ")
                    return self.player.room.dragon.answer(reply)
                else:
                    return self.player.room.dragon.ask()
        else:
            return "There is no dragon in the room. "

    def open_box(self, command):
        tokens = command.split(' ')
        if len(tokens) == 3 and tokens[1] in ['Silver', 'Gold']:
            material = tokens[1]
            for box in self.player.room.boxes:
                if box.material == material:
                    if box.sealed:
                        return f"{material} box is seald, cannot open. "
                    box.open()
                    return f"{material} box opened. "
            return f"{material} box not in room. "
        else:
            return "Invalid command"

    def get_key(self):
        if self.player.has_key:
            return "You already have the key"
        for box in self.player.room.boxes:
            if box.is_open:
                for b in self.boxes:
                    b.seal()
                if box.has_key:
                    self.player.has_key = True
                    return "You have the exit key now. "
                else:
                    return "No key in this box. "
        return "No open box in the room. "

    def unlock_exit(self):
        if self.player.room.exit:
            if self.player.has_key:
                if self.player.room.exit.locked:
                    self.player.room.exit.unlock()
                    return "Exit door is unlocked now. "
                return "Exit door is already unlocked. "
            else: 
                return "You don't have the key to unlock exit door. "
        else: 
            return "No exit door in this room. "

    def leave(self):
        if self.player.room.exit:
            if not self.player.room.exit.locked:
                self.game_over = True
                return "Congratulations! You made it!"
            return "The exit is locked, you cannot leave. "
        return "There is no exit door in this room. "

    def intro(self):
        colors = self.ROOMS
        return "Welcome to ZORK game. There are 5 rooms: " + \
              f"{', '.join(colors[:-1])}, and {colors[-1]}"

    def handle(self, cmd):
        if cmd.startswith("go "):
            return self.go(cmd[3:])
        elif cmd in ["where is the key", "ask me"]:
            return self.ask_dragon(cmd)
        elif cmd.startswith("open "):
            return self.open_box(cmd)
        elif cmd == "get key":
            return self.get_key()
        elif cmd == "unlock exit":
            return self.unlock_exit()
        elif cmd == "exit":
            return self.leave()
        elif cmd == "quit":
            self.game_over = True
            return "User quits. "
        elif cmd == "help":
            return self.help()
        else:
            print("I don't understand that. Type 'help' for commands. ")


    def help(self):
        return """COMMANDS: go north/south/east/west, where is the key, ask me, open Silver/Gold box, get key, 
               unlock exit, exit, quit, help"""

    def play(self):
        print("ZORK: ", self.intro())
        print("ZORK: ", self.player.room)
        while not self.game_over:
            command = input("USER: ")
            print("ZORK: ", self.handle(command))
        print("Goodbye!")




if __name__ == '__main__':
    game = Game()
    game.play()

        
        
        




