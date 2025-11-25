# Restaurant Management System (Python)

This is a basic Restaurant Management System built using core Python.  
The project manages menu display, order taking, bill generation, and saving order records to a file.  
It is designed to be simple and easy to understand, without using any external libraries.

---

## Features

### 1. Menu Display
Shows a list of food items along with their prices.  
The menu is stored inside the program using a dictionary.

### 2. Take Orders
The user can:
- Select food items by item number  
- Enter quantity  
- Add multiple items  
- Finish the order by entering 0  

The system validates the inputs and prevents invalid selections.

### 3. Bill Generation
After placing the order, the program:
- Calculates the total cost  
- Displays item-wise billing (quantity × price)  
- Shows the final payable amount  

### 4. Order History
All orders placed during the current session are stored in memory and can be viewed.

### 5. Save Orders to File
Every order is saved in **data.txt** along with the time it was placed.

---

## How the System Works

1. The program starts with a main menu:
   - Show Menu  
   - Take Order  
   - View All Orders  
   - Exit  

2. When "Take Order" is selected:
   - User chooses items  
   - User enters the quantity  
   - System stores everything in a dictionary  

3. When the order is completed:
   - A detailed bill is generated  
   - The information is saved to **data.txt**

4. Users can view all previous orders from the same session.

---

## File Structure
