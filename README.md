# Simplified Zork Game

## RULES 

The game has 5 rooms named after colors.  
There are 2 boxes a golden and a silver one, which should be in random rooms. One of the
boxes (randomly) contains the key to unlock the Exit door.  
If you open the wrong box, you lose because the other one locks permanently.  
There is a dragon (in a random room each time you play) who knows where the key is. To
tell you, you need to answer to a riddle he will ask you. If you answer correctly, will tell you
which box to open. If your answer is wrong, he will not answer any more.  
The goal is to find the key and then go to the room with the exit, unlock and escape the
building.  

## Map 
![Room Layout](rooms.png)

## Sample Scenario 

Welcome to ZORK game. There are 5 rooms: Green, Yellow, Red, Blue, and White.  
You are in the Yellow room. There is a door North and a door South.  
USER: go south   
You are in the Red room. There is a door North and a door West. There is a Gold box.  
USER: go west   
You are in the Green room. There is a door East and the EXIT South. EXIT is locked.  
USER: unlock exit   
You don’t have the key, EXIT still locked. 
USER: go east   
You are in the Red room. There is a door North and a door West. There is a Gold box.  
USER: go north   
You are in the Yellow room. There is a door North and a door South.  
USER: go north   
You are in the Blue room. There is a door South and a door West. There is a dragon here.   
USER: where is the key    
Dragon says you need to answer a question to tell you where the key is.  
USER: ask me   
Dragon asks “What has to be broken before you can use it?”   
USER: an egg   
Dragon says “correct”, the key is in the Gold box.  
USER: go south   
You are in the Yellow room. There is a door North and a door South.  
USER: go south   
You are in the Red room. There is a door North and a door West. There is a Gold box.  
USER: open box   
Gold box is open   
USER: get key   
You have the EXIT key now   
USER: go west   
You are in the Green room. There is a door East and the EXIT South. EXIT is locked.   
USER: unlock exit   
The EXIT is unlocked now   
USER: exit   
Congratulations! You made it!  