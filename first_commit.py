vegetables=['brinjal','potato','tomato','chillies','cucumber','carrot','beet root']
quantity=[30,25,0,40,20,30,20]
price=[35,30,40,50,20,60,80]
cost_price=[20,20,25,30,10,40,50]
username='koushik'
password='koushik9999'
customer=[]
qcustomer=[]
pcustomer=[]
t_cart=[]
t_quant=[]
total_profit=[]
t=0
while True:
    print('1.Owner')
    print('2.Customer')
    sel=int(input('select the option'))
    if sel==1:
        user=input('enter username:')
        pin=input('enter password:')
        if user==username and pin==password:
            print("Vegetable\tQuantity\tPrice")
            print("-" * 35)
            for v, q, p in zip(vegetables, quantity, price):
                print(f"{v:<10}\t{q:<8}\t{p:<5}")
            print("*" * 35)
            while True:
                print('1.remove vegetable')
                print('2.update vegetable')
                print('3.avaliable vegetables with quantities')
                print('4.user details')
                print('5.view report')
                print('6.revenue')
                print('7.exit')
                ch=int(input('enter the no:'))
                if ch==1:
                    item=input('enter the vegetable:')
                    idx=vegetables.index(item)
                    if quantity[idx]==0 or quantity[idx]>0:
                        vegetables.remove(item)
                        quantity.remove(quantity[idx])
                        price.remove(price[idx])
                        print("*" * 35)
                elif ch==2:
                    item=input('update item:')
                    vegetables.append(item)
                    quant=int(input('enter the quantity:'))
                    quantity.append(quant)
                    prize=int(input('enter the price:'))
                    price.append(prize)
                    print("*" * 35)
                elif ch==3:
                    print("Vegetable\tQuantity\tPrice")
                    print("-" * 35)
                    for v, q, p in zip(vegetables, quantity, price):
                        print(f"{v:<10}\t{q:<8}\t{p:<5}")
                    print("*" * 35)
                elif ch==4:
                    print("customer name\tmobile\t\tprice")
                    print("-" * 35)
                    for v,q,p in zip(customer,qcustomer,pcustomer):
                        print(f"{v:<10}\t{q:<8}\t{p:<5}")
                    print("*" * 35)
                elif ch==5:
                    customers=len(customer)
                    sale=0
                    for i in pcustomer:
                        sale=sale+i
                    out = []
                    for index in range(len(quantity)):
                        if quantity[index] == 0:
                            out.append(vegetables[index])
                    print("metric\t\t\texample")
                    print("-" * 35)
                    print('Total customers',' '*10,customers)
                    print('Today sale',' '*15,sale)
                    print("Out of stock vegetables", out)
                    print("*" * 35)
                elif ch==6:
                    for i in range(len(t_cart)):
                        profit=0
                        item =t_cart[i]
                        qty=t_quant[i]
                        idx = vegetables.index(item)
                        profit=profit+qty*(price[idx]-cost_price[idx])
                        total_profit.append(profit)
                    for i in total_profit:
                        t=t+i
                    print("-" * 35)
                    print('profit is',t)
                    print("*" * 35)
                elif ch==7:
                    print('exit')
                    print("*" * 35)
                    break
                else:
                    print('choose correct option')
                    print("*" * 35)
    if sel==2:
        print("Vegetable\tQuantity\tPrice")
        print("-" * 35)
        for v, q, p in zip(vegetables, quantity, price):
            print(f"{v:<10}\t{q:<8}\t{p:<5}")
        print("*" * 35)
        cart=[]
        qcart=[]
        pcart=[]
        while True:
            print('1.add item to cart')
            print('2.remove item to cart')
            print('3.view cart')
            print('4.billing')
            print('5.exit')
            ch=int(input('choose option'))
            if ch==1:
                item=input('which item do you want to add:')
                idx=vegetables.index(item)
                if item in cart:
                    print(item,'is already in cart')
                    n=int(input('enter the quantity:'))
                    index=cart.index(item)
                    s=qcart[index]+n
                    qcart[index]=s
                    print("*" * 35)
                else:
                    n=int(input('enter the quantity:'))
                    if quantity[idx]>n:
                        cart.append(item)
                        print(n,'kg',item,'is added to cart')
                        qcart.append(n)
                        amount=n*price[idx]
                        pcart.append(amount)
                        quantity[idx]=quantity[idx]-n
                        print("*" * 35)
                    else:
                        print(n,'kg',item,'is not avaliable')
                        print("*" * 35)
            elif ch==2:
                item=input('which item do you want to remove:')
                if item in cart:
                    idx=cart.index(item)
                    index=vegetables.index(item)
                    n=int(input('enter the quantity:'))
                    if n <= qcart[idx]:
                        qcart[idx]=qcart[idx]-n                         
                        pcart[idx] = qcart[idx] * price[index]  
                        quantity[index]=quantity[index]+n
                        print(n,'kg',item ,'is removed from cart') 
                        print("*" * 35)
                    else:
                        print(" You cannot remove more than you added.")
                        print("*" * 35)
                    if n==0:
                        cart.remove(item)
                        print(item,'is removed from cart')
                        print("*" * 35)
                else:
                    print(item,'is not avaliable in cart')
                    print("*" * 35)
            elif ch==3:
                print("Vegetable\tQuantity\tPrice")
                print("-" * 35)
                for v,q,p in zip(cart,qcart,pcart):
                    print(f"{v:<10}\t{q:<8}\t{p:<5}")
                print("*" * 35)
            elif ch==4:
                print('-'*35)
                print(' '*10,'Reciept')
                print('-'*35)
                name=input('enter customer name')
                customer.append(name)
                mobile=input('enter mobile number')
                qcustomer.append(mobile)
                print('-'*35)
                print("Vegetable\tQuantity\tPrice")
                print("-" * 35)
                for v,q,p in zip(cart,qcart,pcart):
                    print(f"{v:<10}\t{q:<8}\t{p:<5}")
                print('-'*35)
                total=0
                for i in pcart:
                    total=total+i
                print('Total',' '*20,total)
                pcustomer.append(total)
                cash=int(input('enter the cash'))
                if cash>=total:
                    print('cash',' '*21,cash)
                    change=cash-total
                    print('change',' '*20,change)
                    print('-'*35)
                else:
                    print('you should pay another',total-cash)
            elif ch==5:
                t_cart=t_cart+cart
                t_quant=t_quant+qcart
                print('exiting')
                print("*" * 35)
                break
            else:
                print('choose correct option')
                print("*" * 35)