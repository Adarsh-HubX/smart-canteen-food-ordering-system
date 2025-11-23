# Smart Canteen Food Ordering System (Python)

This is a simple console-based food ordering system made for a college canteen.  
Students can select items from the menu, enter quantities, and get a final bill with discount and pickup time.

## Features
- Shows complete menu with prices  
- Allows ordering multiple items together  
- Quantity input with validation  
- Discount applied if total bill is above ₹500  
- Auto-generated order number  
- Estimated pickup time (15 minutes)  
- Final bill with full breakdown  
- Error handling for invalid items  

## How to Run
Open the folder in VS Code and run this command in the terminal:

```
python canteen_system.py
```

(Use `python3` instead of python if required)

## Discount Rule
- If the total bill is more than ₹500, a **10% discount** is applied automatically.

## Example Flow
- Student enters their ID  
- Menu is displayed  
- Student selects multiple food items  
- Quantity is asked for each item  
- Bill is generated with discount  
- Pickup time is shown  

## Sample Output
(You can add screenshots of your running program here)

## Future Improvements
- Save order history in a file  
- Add student name and mobile number  
- Add online payment simulation  
- Admin mode for adding/removing menu items  
- Convert into GUI (Tkinter) or web app  
