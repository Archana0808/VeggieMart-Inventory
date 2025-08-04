print("Welcome to VeggieMart-Inventory")

veg=['brinjal','tomato','onion','carrot','potato']
qantity=[40,50,30,50,40]
price=[30,15,20,30,25]
sel_price=[40,25,30,45,35]
password = "rcb"
user_name=[]
user_mobile=[]
total_revenue = 0
total_cost = 0
sale_history={}
sale_veg_names = []
sold_qty = []

while True:
    print("select a role (owner/user):")
    print('1.owner')
    print('2.user')
    print('3.exit')
    ch=input('choose a option:')
    
    if ch == '1':
        print('Welcome')
        i= 1
        while i<= 3:
            user_name = input('Enter your name: ')
            user_mobile = int(input('Enter your mobile number: '))
            pas = input('Enter your password: ')
            
            if pas == password:
                print('Welcome owner')
                print('-' * 50)
                print(f"{'Vegetable name':^20}{'Available quantity':^20}")
                print('-' * 50)
                for veg_name, qty in zip(veg, qantity):
                    print(f"{veg_name:^20}{qty:^20}")
                print('-' * 50)
                break
            else:
                print('Invalid password')
                i += 1

        if i > 3:
            print("Access denied due to too many incorrect attempts")
            break
                   
        while True:
            print('1. add')
            print('2. remove')
            print('3. update')
            print('4. view inventory')
            print('5. view user details')
            print('6. view report')
            print('7. total revenue')
            print('8. exit')
            ch=input("enter your choice:")
            if ch == '1':
                vegtable = input ('what veg do you want to add:')
                if vegtable in veg:
                    print(veg,'this veg is already exist')
                else:
                    qua=int(input('enter your cost'))
                    cost=int(input('enter quantity'))
                    selling_price=int(input('enter new price'))
                    veg.append(vegtable)
                    qantity.append(qua)
                    price.append(cost)
                    sel_price.append(selling_price)
                    print('vegtable,quantity,selling price are added')
            elif ch == '2':
                vegtable=input('which vegtable do you want to remove')
                if vegtable in veg:
                    a = veg.index(vegtable)
                    veg.pop(a)
                    qantity.pop(a)
                    price.pop(a)
                    sel_price.pop(a)
                    print(f"{vegtable} is successfully removed")
                else:
                    print("vegtable not found")
            elif ch == '3':
                 vegtable = input("Enter item to update: ")
                 if vegtable in veg:
                    idx=veg.index(vegtable)
                    up_qua = int(input("New quantity: "))
                    up_price = float(input("New price: "))
                    up_sel_price=float(input('new sel_price:'))
                    qantity[idx]=qantity[idx]+up_qua
                    price[idx]=up_price
                    sel_price[idx]=up_sel_price
                    print("Item updated.")
                    
                 else:
                    print("Item not found.")
            elif ch == '4':
                print("INVENTORY VIEW")
                print()
                print('-'*60)
                print(f"{'vegitable name':^20}{'available quantity':^20}{'price':^20}")
                print('-'*60)
                for i,j,k in zip(veg,qantity,price):
                   print(f"{i:^20}{j:^20}{k:^20}")
                print('-'*60)
            elif ch == '5':
                print("user details")
                if user_name and user_mobile and sale_veg_names and sold_qty:
                        print(user_name)
                        print(user_mobile)
                        print(sale_veg_names,sold_qty)
                else:
                    print("no users found")
            elif ch == '6':
                print(''*10,'REPORT',''*10)
                print()
                print('-'*80)
                print(f"{'vegitable name':^20}{'available quantity':^20}{'price':^20}{'selling price':^20}")
                print('-'*80)
                for i,j,k,l in zip(veg,qantity,price,sel_price):
                   print(f"{i:^20}{j:^20}{k:^20}{l:^20}")
                print('-'*80)
            elif ch == '7':
                total_revenue = 0
                total_cost = 0
                for name, qty in sale_history.items():
                    if name in veg:
                        idx = veg.index(name)
                        total_revenue += sel_price[idx] * qty
                        total_cost += price[idx] * qty
                profit = total_revenue - total_cost
                print(f"Total Revenue = ₹{total_revenue}")
                print(f"Total Cost    = ₹{total_cost}")
                print(f"Total Profit  = ₹{profit}")

            elif ch == '8':
                
                ch=input('do yo want to exit (yes/no):')
                if ch == 'yes':
                    print('Thank you visit again!')
                    break
                else:
                    print('choose correct option')
            else:
                print("choose correct option")
                            
    elif ch == '2':
        print('Welcome customer')
        cart_veg=[]
        cart_qantity=[]
        cart_price=[]
        print()
        print('-' * 50)
        print(f"{'Vegetable name':^20}{'Available quantity':^20}")
        print('-' * 50)
        for veg_name, qty in zip(veg, qantity):
            print(f"{veg_name:^20}{qty:^20}")
        print('-' * 50)
        while True:
            print('1. add')
            print('2. remove')
            print('3. update')
            print('4. view cart')
            print('5. billing')
            print('6. exit')
            ch=input('choose option:')
            if ch == '1': 
                item = input("Enter vegetable to buy: ")
                if item in veg:
                    idx = veg.index(item)
                    qty = float(input("Enter qantity to buy: "))
                    cart_veg.append(item)
                    cart_qantity.append(qty)

                    if qty <= qantity[idx]:
                        amount = sel_price[idx] * qty
                        print(f"Please pay ₹{amount}")
                        qantity[idx] -= qty
                        sale_veg_names.append(item)
                        sold_qty.append(qty)
                        
                       
                    else:
                        print("Out of stock.")
                else:
                    print("Vegetable not found.")
            elif ch == '2':
                item=input('which veg do you want to remove:')
                if item in cart_veg:
                    b=cart_veg.index(item)
                    veg_idx=veg.index(item)
                    qantity[veg_idx] += cart_qantity[b]
                    cart_veg.pop(b)
                    cart_qantity.pop(b)
                    print(item,"item is removed")
                else:
                    print("vegtable is not found")
            elif ch == '3':
                item = input('Which veg do you want to change: ')
                
                if item in cart_veg:
                    ch2 = input('Do you want to (update/remove): ')
                    index = cart_veg.index(item)
                    veg_idx=veg.index(item)

                    if ch2 == 'update':
                        qty = int(input('How much quantity do you want to update: '))
                        if qty <= qantity[veg_idx]:
                            cart_qantity[index] += qty
                            qantity[veg_idx] -= qty
                            print("Cart updated.")
                        else:
                            print("Not enough stock.")
                    
                    elif ch2 == 'remove':
                        qty=int(input('How much quantity do you want to remove'))
                        if qty <= cart_qantity[index]:
                            cart_qantity[index] -= qty
                            qantity[veg_idx] += qty
                            print("Cart updated.")
                        else:
                            print("You don’t have that much in cart.")
                    
                    else:
                        print("Invalid choice. Choose 'update' or 'remove'.")
                
                else:
                    print("Vegetable is not found in the cart.")    
            elif ch == '4':
                print('VIEW CART')
                print()
                print('-' * 50)
                print(f"{'Vegetable name':^20}{'Taken quantity':^20}")
                print('-' * 50)
                if cart_veg:
                    for veg_name, qty in zip(cart_veg, cart_qantity):
                        print(f"{veg_name:^20}{qty:^20}")
                    
                else:
                    print('cart is empty')
                print('-' * 50)
            elif ch == '5':
                print('BILLING')
                while True:
                        user_name=input("Enter your good name:")
                        if user_name.isalpha():
                            break
                        else:
                            print("Invalid user name")
                            continue
            
                while True:
                    user_mobile=input("please enter your mobile number:")
                    if len(user_mobile)==10 and user_mobile.isdigit() and int(user_mobile[0])>=6:
                        print("customer Name:",user_name)
                        print("Mobile number:",user_mobile)
                        break
                    else:
                        print("Invalid mobile number")
                        continue
                    
                total = 0
                print("-" * 40)
                print(f"{'Vegetable':<15}{'Qty':<10}{'Price':<10}")
                print("-" * 40)

                for item, qty in zip(cart_veg, cart_qantity):

                        idx = veg.index(item)
                        cost = sel_price[idx] * qty
                        print(f"{item:<15}{qty:<10}{cost:<10}")
                        total += cost

                        if item in sale_history:
                            sale_history[item] += qty
                        else:
                            sale_history[item] = qty

                print("-" * 40)
                print("Total amount is: ₹",total)
                break

            elif ch == '6':
                ch=input('do yo want to exit (yes/no):')
                if ch == 'yes':
                    print('Thank you visit again!')
                    break
                elif ch == 'no':
                    print('continue shopping')
                    continue
                else:
                    print('choose correct option')
            else:
                print("choose valid option")
    elif ch=='3':
            print("Visit again")
            print("Thankyou")
            break
    else:
            print("Invalid option")
