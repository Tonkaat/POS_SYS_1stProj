'''
NSYS 102 FINAL EXAM

GROUP 2 CODE

Point of Sale System for the Canteen of Mindanao Kokusai Daigaku    


'''

import tkinter as tk
from tkinter import * 
import customtkinter
from tkinter import messagebox
from time import strftime 
from PIL import ImageTk, Image

'''
Making the Point of Sale System functions
(Backend)

'''

# ==============================CALCULATOR FUNCTION============================

# Display error message box
def error_handling(message):   
    if message == "error!": 
        messagebox.showerror("Error", "No Digits to compute!")  
    elif message == "division by zero!":
        messagebox.showerror("Error", "You can not divide a digit by zero!")


# Functions of the numbers in the calculator
def button_one():
    calc_entry.insert(END, "1")


def button_two():
    calc_entry.insert(END, "2")


def button_three():
    calc_entry.insert(END, "3")


def button_four():
    calc_entry.insert(END, "4")


def button_five():
    calc_entry.insert(END, "5")


def button_six():
    calc_entry.insert(END, "6")


def button_seven():
    calc_entry.insert(END, "7")


def button_eight():
    calc_entry.insert(END, "8")


def button_nine():
    calc_entry.insert(END, "9")


def button_zero():
    calc_entry.insert(END, "0")


def button_plus():
    calc_entry.insert(END, "+")


def button_mult():
    calc_entry.insert(END, "*")


def button_minus():
    calc_entry.insert(END, "-")


def button_div():
    calc_entry.insert(END, "/")

# Reset all entries of the calculator
def button_clear():
    calc_entry.delete(0, END)

# Functions of the equal sign
def button_equals():
    try:
        x = calc_entry_var1.get()
        y = eval(x)
        calc_entry.delete(0, END)
        calc_entry.insert(END, y)
    # Error box will be shown due to these mathematical errors
    except ZeroDivisionError: 
        error_handling("division by zero!") 
    except SyntaxError:
        error_handling("error!")

#================================RESET FUNCTION================================

def reset_sales():
    try:
        # Reset all food entries
        food_btn_var1.set(0)
        food_btn_var2.set(0)
        food_btn_var3.set(0)
        food_btn_var4.set(0)
        food_btn_var5.set(0)
        food_btn_var6.set(0)
        food_btn_var7.set(0)
        food_btn_var8.set(0)
        food_btn_var9.set(0)
        food_btn_var10.set(0)
        food_btn_var11.set(0)
        food_btn_var12.set(0)
        food_btn_var13.set(0)
        food_btn_var14.set(0)
        food_btn_var15.set(0)
        food_btn_var16.set(0)
        food_btn_var17.set(0)
        food_btn_var18.set(0)
        food_btn_var19.set(0)
        food_btn_var20.set(0)
        food_btn_var21.set(0)
        food_btn_var22.set(0)
        food_btn_var23.set(0)
        food_btn_var24.set(0)
        food_btn_var25.set(0)
        food_btn_var26.set(0)
        food_btn_var27.set(0)
        food_btn_var28.set(0)
        food_btn_var29.set(0)
        food_btn_var30.set(0)
        food_btn_var31.set(0)
        food_btn_var32.set(0)

        entry_other_food.delete(0, END)

        # Reset all drink entries
        drink_btn_var1.set(0)
        drink_btn_var2.set(0)
        drink_btn_var3.set(0)
        drink_btn_var4.set(0)
        drink_btn_var5.set(0)
        drink_btn_var6.set(0)
        drink_btn_var7.set(0)
        drink_btn_var8.set(0)
        drink_btn_var9.set(0)
        drink_btn_var10.set(0)
        drink_btn_var11.set(0)
        drink_btn_var12.set(0)
        drink_btn_var13.set(0)
        drink_btn_var14.set(0)

        entry_other_drink.delete(0, END)

        global quantity_list # Make quantity_list global

        # Reset all quantity options of food and drink
        food_qty_opt_var1.set(quantity_list[0])
        food_qty_opt_var2.set(quantity_list[0])
        food_qty_opt_var3.set(quantity_list[0])
        food_qty_opt_var4.set(quantity_list[0])
        food_qty_opt_var5.set(quantity_list[0])
        food_qty_opt_var6.set(quantity_list[0])
        food_qty_opt_var7.set(quantity_list[0])
        food_qty_opt_var8.set(quantity_list[0])
        food_qty_opt_var9.set(quantity_list[0])
        food_qty_opt_var10.set(quantity_list[0])
        food_qty_opt_var11.set(quantity_list[0])
        food_qty_opt_var12.set(quantity_list[0])
        food_qty_opt_var13.set(quantity_list[0])
        food_qty_opt_var14.set(quantity_list[0])
        food_qty_opt_var15.set(quantity_list[0])
        food_qty_opt_var16.set(quantity_list[0])
        food_qty_opt_var17.set(quantity_list[0])
        food_qty_opt_var18.set(quantity_list[0])
        food_qty_opt_var19.set(quantity_list[0])
        food_qty_opt_var20.set(quantity_list[0])
        food_qty_opt_var21.set(quantity_list[0])
        food_qty_opt_var22.set(quantity_list[0])
        food_qty_opt_var23.set(quantity_list[0])
        food_qty_opt_var24.set(quantity_list[0])
        food_qty_opt_var25.set(quantity_list[0])
        food_qty_opt_var26.set(quantity_list[0])
        food_qty_opt_var27.set(quantity_list[0])
        food_qty_opt_var28.set(quantity_list[0])
        food_qty_opt_var29.set(quantity_list[0])
        food_qty_opt_var30.set(quantity_list[0])
        food_qty_opt_var31.set(quantity_list[0])
        food_qty_opt_var32.set(quantity_list[0])

        drink_qty_opt_var1.set(quantity_list[0])
        drink_qty_opt_var2.set(quantity_list[0])
        drink_qty_opt_var3.set(quantity_list[0])
        drink_qty_opt_var4.set(quantity_list[0])
        drink_qty_opt_var5.set(quantity_list[0])
        drink_qty_opt_var6.set(quantity_list[0])
        drink_qty_opt_var7.set(quantity_list[0])
        drink_qty_opt_var8.set(quantity_list[0])
        drink_qty_opt_var9.set(quantity_list[0])
        drink_qty_opt_var10.set(quantity_list[0])
        drink_qty_opt_var11.set(quantity_list[0])
        drink_qty_opt_var12.set(quantity_list[0])
        drink_qty_opt_var13.set(quantity_list[0])
        drink_qty_opt_var14.set(quantity_list[0])
        
        # Reset all entries
        entry_cost_food.delete(0, END)
        entry_cost_drink.delete(0, END)
        entry_price_other_food.delete(0, END)
        total_entry.delete(0, END)
        receipt.delete("1.0", END)
        items_quantity_price.clear()
        messagebox.showinfo("Next Customer!", "Serve the next customer please!") # This info pop up after the reset 
    except NameError:
        messagebox.showerror("Error!", "Nothing to clear!") # This error pop up when there is nothing to reset


#===============================TOTAL SALES FUNCTIONS(FOOD)========================================
def total_sales():
    # All the prices of the food menu
    food_price_tag = {"pastil": 20, "siomai":25,"fudgee-bar":12,"pizza-roll":20, "pancake":10, "rebisco":10, "combi":10, 
                      "oreo":12,"buddy":10, "hi-ro":10, "kwek-kwek":20,"choco-mocho":10,"dewberry":12,"skyflakes":10,"nissin-yakisoba-small":35,
                      "nissin-cupnoodles":35,"nissin-yakisoba-large":40,"lumpia":10,"bread-pan":15, "potato-fries":10,
                      "mang-juan":10, "piattos":22,"v-cut":22,"onion-rings":10,"mr-chip":10,"oishi":10,"chippy":10,
                      "cheezy":10,"nagaraya":15,"cal-cheese":16,"j&j-knots":12,"eggnog":12, "other": entry_price_other_food_var.get()}    

    global items_quantity_price # Make items_quantity_price global
    items_quantity_price = [] # This used to get the prices

    # Food button functions
    if food_btn_var1.get() == 1:
        pastil_results = int(food_qty_opt_var1.get()) * food_price_tag["pastil"]    # Chosen quantity multiply by the original price of the product
        pastil_tuple = ("pastil", str(food_qty_opt_var1.get()), "20")   # A tuple to be display in the receipt
        items_quantity_price.append(pastil_tuple)   # Appends the tuple into the items_quantity_price which will be display in the receipt
    else:
        pastil_results = 0  # If the product was not selected then there is no function

    if food_btn_var2.get() == 1:
        siomai_results = int(food_qty_opt_var2.get()) * food_price_tag["siomai"]
        siomai_tuple = ("siomai", str(food_qty_opt_var2.get()), "25")
        items_quantity_price.append(siomai_tuple)
    else:
        siomai_results = 0

    if food_btn_var3.get() == 1:
        pizzaroll_results = int(food_qty_opt_var3.get()) * food_price_tag["siomai"]
        pizzaroll_tuple = ("pizzaroll", str(food_qty_opt_var3.get()), "20")
        items_quantity_price.append(pizzaroll_tuple)
    else:
        pizzaroll_results = 0

    if food_btn_var4.get() == 1:
        pancake_results = int(food_qty_opt_var4.get()) * food_price_tag["siomai"]
        pancake_tuple = ("pancake", str(food_qty_opt_var4.get()), "10")
        items_quantity_price.append(pancake_tuple)
    else:
        pancake_results = 0

    if food_btn_var5.get() == 1:
        fudgeebar_results = int(food_qty_opt_var5.get()) * food_price_tag["fudgee-bar"]
        fudgeebar_tuple = ("fudgee-bar", str(food_qty_opt_var5.get()), "12")
        items_quantity_price.append(fudgeebar_tuple)
    else:
        fudgeebar_results = 0

    if food_btn_var6.get() == 1:
        rebisco_results = int(food_qty_opt_var6.get()) * food_price_tag["rebisco"]
        rebisco_tuple = ("rebisco", str(food_qty_opt_var6.get()), "10")
        items_quantity_price.append(rebisco_tuple)
    else:
        rebisco_results = 0

    if food_btn_var7.get() == 1:
        combi_results = int(food_qty_opt_var7.get()) * food_price_tag["combi"]
        combi_tuple = ("combi", str(food_qty_opt_var7.get()), "10")
        items_quantity_price.append(combi_tuple)
    else:
        combi_results = 0

    if food_btn_var8.get() == 1:
        oreo_results = int(food_qty_opt_var8.get()) * food_price_tag["oreo"]
        oreo_tuple = ("oreo", str(food_qty_opt_var8.get()), "12")
        items_quantity_price.append(oreo_tuple)
    else:
        oreo_results = 0

    if food_btn_var9.get() == 1:
        buddy_results = int(food_qty_opt_var9.get()) * food_price_tag["buddy"]
        buddy_tuple = ("buddy", str(food_qty_opt_var9.get()), "10")
        items_quantity_price.append(buddy_tuple)
    else:
        buddy_results = 0

    if food_btn_var10.get() == 1:
        hiro_results = int(food_qty_opt_var10.get()) * food_price_tag["hi-ro"]
        hiro_tuple = ("hi-ro", str(food_qty_opt_var10.get()), "10")
        items_quantity_price.append(hiro_tuple)
    else:
        hiro_results = 0

    if food_btn_var11.get() == 1:
        kwekkwek_results = int(food_qty_opt_var11.get()) * food_price_tag["kwek-kwek"]
        kwekkwek_tuple = ("kwek-kwek", str(food_qty_opt_var11.get()), "20")
        items_quantity_price.append(kwekkwek_tuple)
    else:
        kwekkwek_results = 0

    if food_btn_var12.get() == 1:
        chocomocho_results = int(food_qty_opt_var12.get()) * food_price_tag["choco-mocho"]
        chocomocho_tuple = ("choco-moocho", str(food_qty_opt_var12.get()), "10")
        items_quantity_price.append(chocomocho_tuple)
    else:
        chocomocho_results = 0

    if food_btn_var13.get() == 1:
        dewberry_results = int(food_qty_opt_var13.get()) * food_price_tag["dewberry"]
        dewberry_tuple = ("dewberry", str(food_qty_opt_var13.get()), "12")
        items_quantity_price.append(dewberry_tuple)
    else:
        dewberry_results = 0

    if food_btn_var14.get() == 1:
        skyflakes_results = int(food_qty_opt_var14.get()) * food_price_tag["skyflakes"]
        skyflakes_tuple = ("skyflakes", str(food_qty_opt_var14.get()), "10")
        items_quantity_price.append(skyflakes_tuple)
    else:
        skyflakes_results = 0

    if food_btn_var15.get() == 1:
        yakisobasmall_results = int(food_qty_opt_var15.get()) * food_price_tag["nissin-yakisoba-small"]
        yakisobasmall_tuple = ("yakisoba-S", str(food_qty_opt_var15.get()), "35")
        items_quantity_price.append(yakisobasmall_tuple)
    else:
        yakisobasmall_results = 0

    if food_btn_var16.get() == 1:
        yakisobalarge_results = int(food_qty_opt_var16.get()) * food_price_tag["nissin-yakisoba-large"]
        yakisobalarge_tuple = ("yakisoba-L", str(food_qty_opt_var16.get()), "40")
        items_quantity_price.append(yakisobalarge_tuple)
    else:
        yakisobalarge_results = 0
  
    if food_btn_var17.get() == 1:
        nissincup_results = int(food_qty_opt_var17.get()) * food_price_tag["nissin-cupnoodles"]
        nissincup_tuple = ("nissin-cup", str(food_qty_opt_var17.get()), "35")
        items_quantity_price.append(nissincup_tuple)
    else:
        nissincup_results = 0

    if food_btn_var18.get() == 1:
        lumpia_results = int(food_qty_opt_var18.get()) * food_price_tag["lumpia"]
        lumpia_tuple = ("lumpia", str(food_qty_opt_var18.get()), "10")
        items_quantity_price.append(lumpia_tuple)
    else:
        lumpia_results = 0

    if food_btn_var19.get() == 1:
        breadpan_results = int(food_qty_opt_var19.get()) * food_price_tag["bread-pan"]
        breadpan_tuple = ("bread-pan", str(food_qty_opt_var19.get()), "15")
        items_quantity_price.append(breadpan_tuple)
    else:
        breadpan_results = 0

    if food_btn_var20.get() == 1:
        potatofries_results = int(food_qty_opt_var20.get()) * food_price_tag["potato-fries"]
        potatofries_tuple = ("potato-fries", str(food_qty_opt_var20.get()), "10")
        items_quantity_price.append(potatofries_tuple)
    else:
        potatofries_results = 0

    if food_btn_var21.get() == 1:
        mangjuan_results = int(food_qty_opt_var21.get()) * food_price_tag["mang-juan"]
        mangjuan_tuple = ("mang-juan", str(food_qty_opt_var21.get()), "10")
        items_quantity_price.append(mangjuan_tuple)
    else:
        mangjuan_results = 0

    if food_btn_var22.get() == 1:
        piattos_results = int(food_qty_opt_var22.get()) * food_price_tag["piattos"]
        piattos_tuple = ("piattos", str(food_qty_opt_var22.get()), "22")
        items_quantity_price.append(piattos_tuple)
    else:
        piattos_results = 0

    if food_btn_var23.get() == 1:
        vcut_results = int(food_qty_opt_var23.get()) * food_price_tag["v-cut"]
        vcut_tuple = ("v-cut", str(food_qty_opt_var23.get()), "22")
        items_quantity_price.append(vcut_tuple)
    else:
        vcut_results = 0

    if food_btn_var24.get() == 1:
        onionrings_results = int(food_qty_opt_var24.get()) * food_price_tag["onion-rings"]
        onionrings_tuple = ("onion-rings", str(food_qty_opt_var24.get()), "20")
        items_quantity_price.append(onionrings_tuple)
    else:
        onionrings_results = 0

    if food_btn_var25.get() == 1:
        mrchip_results = int(food_qty_opt_var25.get()) * food_price_tag["mr-chip"]
        mrchip_tuple = ("mr-chip", str(food_qty_opt_var25.get()), "10")
        items_quantity_price.append(mrchip_tuple)
    else:
        mrchip_results = 0

    if food_btn_var26.get() == 1:
        oishi_results = int(food_qty_opt_var26.get()) * food_price_tag["oishi"]
        oishi_tuple = ("oishi", str(food_qty_opt_var26.get()), "10")
        items_quantity_price.append(oishi_tuple)
    else:
        oishi_results = 0

    if food_btn_var27.get() == 1:
        chippy_results = int(food_qty_opt_var27.get()) * food_price_tag["chippy"]
        chippy_tuple = ("chippy", str(food_qty_opt_var27.get()), "10")
        items_quantity_price.append(chippy_tuple)
    else:
        chippy_results = 0
  
    if food_btn_var28.get() == 1:
        cheezy_results = int(food_qty_opt_var28.get()) * food_price_tag["cheezy"]
        cheezy_tuple = ("cheezy", str(food_qty_opt_var28.get()), "10")
        items_quantity_price.append(cheezy_tuple)
    else:
        cheezy_results = 0

    if food_btn_var29.get() == 1:
        nagaraya_results = int(food_qty_opt_var29.get()) * food_price_tag["nagaraya"]
        nagaraya_tuple = ("nagaraya", str(food_qty_opt_var29.get()), "15")
        items_quantity_price.append(nagaraya_tuple)
    else:
        nagaraya_results = 0

    if food_btn_var30.get() == 1:
        calcheese_results = int(food_qty_opt_var30.get()) * food_price_tag["cal-cheese"]
        calcheese_tuple = ("cal-cheese", str(food_qty_opt_var30.get()), "16")
        items_quantity_price.append(calcheese_tuple)
    else:
        calcheese_results = 0

    if food_btn_var31.get() == 1:
        jjknots_results = int(food_qty_opt_var31.get()) * food_price_tag["j&j-knots"]
        jjknots_tuple = ("j&j-knots", str(food_qty_opt_var31.get()), "12")
        items_quantity_price.append(jjknots_tuple)
    else:
        jjknots_results = 0

    if food_btn_var32.get() == 1:
        eggnog_results = int(food_qty_opt_var32.get()) * food_price_tag["eggnog"]
        eggnog_tuple = ("eggnog", str(food_qty_opt_var32.get()), "12")
        items_quantity_price.append(eggnog_tuple)
    else:
        eggnog_results = 0


    

    try:
        # Make other_item_results and total_cost_of_food global
        global other_food_results
        global total_cost_of_food

        # Other food menu function
        if entry_other_food.get():
            other_food_results = int(food_qty_opt_other_var.get()) * int(entry_price_other_food_var.get())
            other_tuple = (entry_other_food.get(), str(food_qty_opt_other_var.get()), entry_price_other_food_var.get())
            items_quantity_price.append(other_tuple)
        else:
            other_food_results = 0

        total_cost_of_food = (pastil_results + siomai_results + fudgeebar_results + pizzaroll_results + pancake_results + rebisco_results 
                              + combi_results + oreo_results + buddy_results + hiro_results + kwekkwek_results + chocomocho_results 
                               + dewberry_results + skyflakes_results + yakisobasmall_results + yakisobalarge_results + nissincup_results 
                               + lumpia_results + breadpan_results + potatofries_results + mangjuan_results + piattos_results + vcut_results
                               + onionrings_results + mrchip_results + oishi_results + chippy_results + cheezy_results + nagaraya_results +
                               + calcheese_results + jjknots_results + eggnog_results + other_food_results) #adds all the selected food items
        
        
        entry_cost_food.delete(0, END) # Reset the cost of food entry whenever the total button is pressed again to prevent bugs
        entry_cost_food.insert(0, "PHP " + str(total_cost_of_food)) # Insert the selected items

    except NameError:
        error_handling("error!")
    except ValueError:
        messagebox.showerror("Error!", "Price your items first, before finding the total.")


#==================================TOTAL SALES FUNCTIONS(DRINKS)========================================
        
    drink_price_tag = {"c2":20,"royal":20,"sprite":20,"zesto":15,"chuckie":40,"water-350ml":10,"water-550ml":15,
                    "milo":12,"bear-brand":15,"kopiko-black":10,"great-taste":12,"kopiko-brown":10,"nescafe-black":4, 
                    "real-leaf":35,"other": entry_price_other_drink_var.get()}

    if drink_btn_var1.get() == 1:
        c2_results = int(drink_qty_opt_var1.get()) * drink_price_tag["c2"]
        c2_tuple = ("C2", str(drink_qty_opt_var1.get()), "20")
        items_quantity_price.append(c2_tuple)
    else:
        c2_results = 0

    if drink_btn_var2.get() == 1:
        royal_results = int(drink_qty_opt_var2.get()) * drink_price_tag["royal"]
        royal_tuple = ("royal", str(drink_qty_opt_var2.get()), "20")
        items_quantity_price.append(royal_tuple)
    else:
        royal_results = 0

    if drink_btn_var3.get() == 1:
        sprite_results = int(drink_qty_opt_var3.get()) * drink_price_tag["sprite"]
        sprite_tuple = ("sprite", str(drink_qty_opt_var3.get()), "20")
        items_quantity_price.append(sprite_tuple)
    else:
        sprite_results = 0

    if drink_btn_var4.get() == 1:
        zesto_results = int(drink_qty_opt_var4.get()) * drink_price_tag["zesto"]
        zesto_tuple = ("zesto", str(drink_qty_opt_var4.get()), "15")
        items_quantity_price.append(zesto_tuple)
    else:
        zesto_results = 0

    if drink_btn_var5.get() == 1:
        chuckie_results = int(drink_qty_opt_var5.get()) * drink_price_tag["chuckie"]
        chuckie_tuple = ("chuckie", str(drink_qty_opt_var5.get()), "40")
        items_quantity_price.append(chuckie_tuple)
    else:
        chuckie_results = 0

    if drink_btn_var6.get() == 1:
        water350_results = int(drink_qty_opt_var6.get()) * drink_price_tag["water-350ml"]
        water350_tuple = ("water-350ml", str(drink_qty_opt_var6.get()), "10")
        items_quantity_price.append(water350_tuple)
    else:
        water350_results = 0

    if drink_btn_var7.get() == 1:
        water550_results = int(drink_qty_opt_var7.get()) * drink_price_tag["water-550ml"]
        water550_tuple = ("water-550ml", str(drink_qty_opt_var7.get()), "15")
        items_quantity_price.append(water550_tuple)
    else:
        water550_results = 0

    if drink_btn_var8.get() == 1:
        milo_results = int(drink_qty_opt_var8.get()) * drink_price_tag["milo"]
        milo_tuple = ("milo", str(drink_qty_opt_var8.get()), "12")
        items_quantity_price.append(milo_tuple)
    else:
        milo_results = 0

    if drink_btn_var9.get() == 1:
        bearbrand_results = int(drink_qty_opt_var9.get()) * drink_price_tag["bear-brand"]
        bearbrand_tuple = ("bear-brand", str(drink_qty_opt_var9.get()), "15")
        items_quantity_price.append(bearbrand_tuple)
    else:
        bearbrand_results = 0

    if drink_btn_var10.get() == 1:
        kopikoblack_results = int(drink_qty_opt_var10.get()) * drink_price_tag["kopiko-black"]
        kopikoblack_tuple = ("kopiko-blk", str(drink_qty_opt_var10.get()), "10")
        items_quantity_price.append(kopikoblack_tuple)
    else:
        kopikoblack_results = 0

    if drink_btn_var11.get() == 1:
        greattaste_results = int(drink_qty_opt_var11.get()) * drink_price_tag["great-taste"]
        greattaste_tuple = ("great-taste", str(drink_qty_opt_var11.get()), "12")
        items_quantity_price.append(greattaste_tuple)
    else:
        greattaste_results = 0

    if drink_btn_var12.get() == 1:
        kopikobrown_results = int(drink_qty_opt_var12.get()) * drink_price_tag["kopiko-brown"]
        kopikobrown_tuple = ("kopiko-brwn", str(drink_qty_opt_var12.get()), "10")
        items_quantity_price.append(kopikobrown_tuple)
    else:
        kopikobrown_results = 0

    if drink_btn_var13.get() == 1:
        nescafeblack_results = int(drink_qty_opt_var13.get()) * drink_price_tag["nescafe-black"]
        nescafeblack_tuple = ("nescafe-blk", str(drink_qty_opt_var13.get()), "4")
        items_quantity_price.append(nescafeblack_tuple)
    else:
        nescafeblack_results = 0

    if drink_btn_var14.get() == 1:
        realleaf_results = int(drink_qty_opt_var14.get()) * drink_price_tag["real-leaf"]
        realeaf_tuple = ("real-leaf", str(drink_qty_opt_var14.get()), "35")
        items_quantity_price.append(realeaf_tuple)
    else:
        realleaf_results = 0

    try:
        global other_drink_item_results

        if entry_other_drink.get():
            other_drink_item_results = int(drink_qty_opt_other_var.get()) * int(entry_price_other_drink_var.get())
            other_drink_tuple = (entry_other_drink.get(), str(drink_qty_opt_other_var.get()), entry_price_other_drink_var.get())
            items_quantity_price.append(other_drink_tuple)
        else:

            other_drink_item_results = 0

        global total_cost_of_drink

        total_cost_of_drink = (c2_results + royal_results + sprite_results + zesto_results + chuckie_results + water350_results + water550_results
                               + milo_results + bearbrand_results + kopikoblack_results + greattaste_results + kopikobrown_results + nescafeblack_results 
                               + realleaf_results + other_drink_item_results)

        entry_cost_drink.delete(0, END)
        entry_cost_drink.insert(0, "PHP " + str(total_cost_of_drink))

        total_entry.delete(0, END)
        total_entry.insert(0, "PHP " + str(total_cost_of_drink + total_cost_of_food))
    except NameError:
        error_handling("error!")
    except ValueError:
        messagebox.showerror("Error!", "Price your items first, before finding the total.")

#=============================RECEIPT FUNCTIONS===========================================

def print_receipt():
    try:
        # Reset all the strings inside the receipt when the receipt button is pressed
        receipt.delete("1.0", END) 

        # Header for the receipt
        receipt.insert(END,"\n\n" "          MKD CANTEEN" + "\n")
        receipt.insert(END, " " + "\n")

        # Loop through the items_quantity_price list and insert details into the receipt
        x = 0
        while True:
            receipt.insert(END, items_quantity_price[x][0] + " :  " + items_quantity_price[x][1] + " each @ PHP " +
                                 items_quantity_price[x][2] + "\n")
            x += 1

            if x < len(items_quantity_price):
                continue # Continue the loop If there are more items left 
            else:
                break # Break the loop if there are no items left

        # Insert cost details into the receipt
        receipt.insert(END, " " + "\n")
        receipt.insert(END, "Cost of Food : " + entry_cost_food_var.get() + "\n")
        receipt.insert(END, "Cost of Drink: " + entry_cost_drink_var.get() + "\n\n")
        receipt.insert(END, "Total Cost   : " + total_var.get() + "\n")
        receipt.insert(END, " " + "\n")

        # Footer for the receipt
        receipt.insert(END, " ***** ありがとうございます         またお越しくださいませ！！ *****" + "\n")

    except IndexError:
        # Handle the case where the items_quantity_price list is empty or not properly structured
        messagebox.showerror("Error!", "select items first! Thank you!")
    except NameError:
        # Handle the case where some variables (e.g., entry_cost_food_var, entry_cost_drink_var, total_var) are not defined
        messagebox.showerror("Error!", "select items first! Thank you!")


#==============================EXIT FUNCTION======================================
def exit_program():
    root.destroy() #Ends the application



'''
MAKING THE POINT OF SALE SYSTEM USER INTERFACE
(FRONT END)

'''


#==============================SETTINGS===========================
# Create the window
root = tk.Tk() 

# Disables the Minimize/Maximize window
root.resizable(0,0) 

# Dimensions of the window
root.geometry("1200x800") 

# Title of the UI
root.title ("Canteen POS") 

# Configure the UI
root.configure (background="#102039")
color = ("#102039")

#===================FRAMES===========================================

# Food Scroll Frame
food_scroll_frame = customtkinter.CTkScrollableFrame(root,
    orientation='vertical',
    width=350,
    height=400,
    fg_color=color,
    )
food_scroll_frame.place(x=60, y=160)

# Drink Scroll Frame
drink_scroll_frame = customtkinter.CTkScrollableFrame(root,
    orientation='vertical',
    width=350,
    height=400,
    fg_color=color,
    )
drink_scroll_frame.place(x=450, y=160)

# Bottom Frame
bottom_frame = Frame(root, bg=color, width=1200, height=200)
bottom_frame.pack(side=BOTTOM)



#==============================LABELS============================

# Title Label
label = tk.Label(text="POS SYSTEM", font=('Arial Black', 32), fg=('#F6C4B8'), bg=color)
label.place(x=60)

# Food Label
label2 = tk.Label(text="FOOD", font=('Arial Black', 24), fg=('white'), bg=color)
label2.place(x=60, y=80)

# Drink Label
label3 = tk.Label(text="DRINK", font=('Arial Black', 24), fg=('white'), bg=color)
label3.place(x=460, y=80)



#==============================FOOD BUTTONS============================

food_btn_var1 = IntVar() # Creates an Integer variable in order to track the state of the check button
food_btn1 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="PASTIL", variable=food_btn_var1, indicatoron=False) # indicatoron=FALSE is used to make the checkbutton appear as a simple button
food_btn1.pack(pady=10,anchor=W) # Pack the food button into the frame

food_btn_var2 = IntVar()
food_btn2 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="SIOMAI", variable=food_btn_var2, indicatoron=False)
food_btn2.pack(pady=10,anchor=W)

food_btn_var3 = IntVar()
food_btn3 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="PIZZA ROLL", variable=food_btn_var3,  indicatoron=False)
food_btn3.pack(pady=10,anchor=W)

food_btn_var4 = IntVar()
food_btn4 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="PANCAKE", variable=food_btn_var4,  indicatoron=False)
food_btn4.pack(pady=10,anchor=W)

food_btn_var5 = IntVar()
food_btn5 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="FUDGEE BAR", variable=food_btn_var5,  indicatoron=False)
food_btn5.pack(pady=10,anchor=W)

food_btn_var6 = IntVar()
food_btn6 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="REBISCO", variable=food_btn_var6, indicatoron=False)
food_btn6.pack(pady=10,anchor=W)

food_btn_var7 = IntVar()
food_btn7 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="COMBI",  variable=food_btn_var7,  indicatoron=False)
food_btn7.pack(pady=10,anchor=W)

food_btn_var8 = IntVar()
food_btn8 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="OREO",  variable=food_btn_var8,  indicatoron=False)
food_btn8.pack(pady=10,anchor=W)

food_btn_var9 = IntVar()
food_btn9 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="BUDDY",  variable=food_btn_var9,  indicatoron=False)
food_btn9.pack(pady=10,anchor=W)

food_btn_var10 = IntVar()
food_btn10 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="HI-RO", variable=food_btn_var10,  indicatoron=False)
food_btn10.pack(pady=10,anchor=W)

food_btn_var11 = IntVar()
food_btn11 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="KWEK-KWEK", variable=food_btn_var11,  indicatoron=False)
food_btn11.pack(pady=10,anchor=W)

food_btn_var12 = IntVar()
food_btn12 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="CHOCO MOCHO", variable=food_btn_var12,  indicatoron=False)
food_btn12.pack(pady=10,anchor=W)

food_btn_var13 = IntVar()
food_btn13 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="DEWBERRY", variable=food_btn_var13,  indicatoron=False)
food_btn13.pack(pady=10,anchor=W)

food_btn_var14 = IntVar()
food_btn14 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="SKYFLAKES", variable=food_btn_var14,  indicatoron=False)
food_btn14.pack(pady=10,anchor=W)

food_btn_var15 = IntVar()
food_btn15 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="YAKISOBA S", variable=food_btn_var15,  indicatoron=False)
food_btn15.pack(pady=10,anchor=W)

food_btn_var16 = IntVar()
food_btn16 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="YAKISOBA L", variable=food_btn_var16,  indicatoron=False)
food_btn16.pack(pady=10,anchor=W)

food_btn_var17 = IntVar()
food_btn17 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="NISSIN CUP", variable=food_btn_var17,  indicatoron=False)
food_btn17.place(x=170,y=9) # .place is used to place the button to a specific coordinates

food_btn_var18 = IntVar()
food_btn18 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="LUMPIA", variable=food_btn_var18,  indicatoron=False)
food_btn18.place(x=170, y=76)

food_btn_var19 = IntVar()
food_btn19 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="BREAD PAN", variable=food_btn_var19,  indicatoron=False)
food_btn19.place(x=170, y=143)

food_btn_var20 = IntVar()
food_btn20 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="POTATO FRIES", variable=food_btn_var20,  indicatoron=False)
food_btn20.place(x=170, y=208)

food_btn_var21 = IntVar()
food_btn21 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="MANG JUAN", variable=food_btn_var21,  indicatoron=False)
food_btn21.place(x=170, y=273)

food_btn_var22 = IntVar()
food_btn22 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="PIATTOS", variable=food_btn_var22,  indicatoron=False)
food_btn22.place(x=170, y=339)

food_btn_var23 = IntVar()
food_btn23 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="VCUT", variable=food_btn_var23,  indicatoron=False)
food_btn23.place(x=170, y=405)

food_btn_var24 = IntVar()
food_btn24 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="ONION RINGS", variable=food_btn_var24,  indicatoron=False)
food_btn24.place(x=170, y=471)

food_btn_var25 = IntVar()
food_btn25 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="MR CHIPS", variable=food_btn_var25,  indicatoron=False)
food_btn25.place(x=170, y=537)

food_btn_var26 = IntVar()
food_btn26 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="OISHI", variable=food_btn_var26,  indicatoron=False)
food_btn26.place(x=170, y=603)

food_btn_var27 = IntVar()
food_btn27 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="CHIPPY", variable=food_btn_var27,  indicatoron=False)
food_btn27.place(x=170, y=669)

food_btn_var28 = IntVar()
food_btn28 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="CHEEZY", variable=food_btn_var28,  indicatoron=False)
food_btn28.place(x=170, y=735)

food_btn_var29 = IntVar()
food_btn29 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="NAGARAYA", variable=food_btn_var29,  indicatoron=False)
food_btn29.place(x=170, y=801)

food_btn_var30 = IntVar()
food_btn30 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="CAL CHEESE", variable=food_btn_var30,  indicatoron=False)
food_btn30.place(x=170, y=867)

food_btn_var31 = IntVar()
food_btn31 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="J&J KNOTS", variable=food_btn_var31,  indicatoron=False)
food_btn31.place(x=170, y=933)

food_btn_var32 = IntVar()
food_btn32 = tk.Checkbutton(food_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="EGGNOG", variable=food_btn_var32,  indicatoron=False)
food_btn32.place(x=170, y=999)



# Other food label
label_other_food = tk.Label(food_scroll_frame, text="Other:", font=('Arial Black', 12), fg=('white'), bg=color)
label_other_food.pack(pady=10, anchor=W)

# Other food price label
label_other_food_price = tk.Label(food_scroll_frame, text="Php", font=('Arial Black', 12), fg=('white'), bg=color)
label_other_food_price.place(x=147, y=1067)

# Other food entry box
entry_other_food = tk.Entry(food_scroll_frame, width=10)
entry_other_food.place(x=62, y=1072)

# Other food price entry box
entry_price_other_food_var = StringVar()
entry_price_other_food = Entry(food_scroll_frame, textvariable=entry_price_other_food_var, width=8)
entry_price_other_food.place(x=190, y=1072)


#==============================DRINK BUTTONS============================

drink_btn_var1= IntVar()
drink_btn1 = tk.Checkbutton(drink_scroll_frame,  borderwidth=5, width=16, height=2, background='#4B969B', text="C2", variable=drink_btn_var1, indicatoron=False)
drink_btn1.pack(pady=10,anchor=W)

drink_btn_var2= IntVar()
drink_btn2 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="ROYAL", variable=drink_btn_var2, indicatoron=False)
drink_btn2.pack(pady=10,anchor=W)

drink_btn_var3= IntVar()
drink_btn3 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="SPRITE", variable=drink_btn_var3, indicatoron=False)
drink_btn3.pack(pady=10,anchor=W)

drink_btn_var4= IntVar()
drink_btn4 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="ZESTO",  variable=drink_btn_var4, indicatoron=False)
drink_btn4.pack(pady=10,anchor=W)

drink_btn_var5= IntVar()
drink_btn5 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="CHUCKIE", variable=drink_btn_var5, indicatoron=False)
drink_btn5.pack(pady=10,anchor=W)

drink_btn_var6= IntVar()
drink_btn6 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="WATER 350ML", variable=drink_btn_var6, indicatoron=False)
drink_btn6.pack(pady=10,anchor=W)

drink_btn_var7= IntVar()
drink_btn7 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="WATER 550ML", variable=drink_btn_var7, indicatoron=False)
drink_btn7.pack(pady=10,anchor=W)

drink_btn_var8= IntVar()
drink_btn8 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="MILO", variable=drink_btn_var8, indicatoron=False)
drink_btn8.place(x=170,y=9)

drink_btn_var9= IntVar()
drink_btn9 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="BEAR BRAND", variable=drink_btn_var9, indicatoron=False)
drink_btn9.place(x=170, y=76)

drink_btn_var10= IntVar()
drink_btn10 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="KOPIKO BLK", variable=drink_btn_var10, indicatoron=False)
drink_btn10.place(x=170, y=143)

drink_btn_var11= IntVar()
drink_btn11 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="GREAT TASTE", variable=drink_btn_var11, indicatoron=False)
drink_btn11.place(x=170, y=208)

drink_btn_var12= IntVar()
drink_btn12 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="KOPIKO BRN", variable=drink_btn_var12, indicatoron=False)
drink_btn12.place(x=170, y=273)

drink_btn_var13= IntVar()
drink_btn13 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="NESCAFE BLK", variable=drink_btn_var13, indicatoron=False)
drink_btn13.place(x=170, y=339)

drink_btn_var14= IntVar()
drink_btn14 = tk.Checkbutton(drink_scroll_frame, borderwidth=5, width=16, height=2, background='#4B969B', text="REAL LEAF", variable=drink_btn_var14, indicatoron=False)
drink_btn14.place(x=170, y=405)


# Other drink label
label_other_drink = tk.Label(drink_scroll_frame, text="Other:", font=('Arial Black', 12), fg=('white'), bg=color)
label_other_drink.pack(pady=10, anchor=W)

# Other drink price label
label_other_drink_price = tk.Label(drink_scroll_frame, text="Php", font=('Arial Black', 12), fg=('white'), bg=color)
label_other_drink_price.place(x=147, y=474)

# Other drink entry box
entry_other_drink = tk.Entry(drink_scroll_frame, width=10)
entry_other_drink.place(x=62, y=479)

# Other drink price entry box
entry_price_other_drink_var = tk.StringVar()
entry_price_other_drink = tk.Entry(drink_scroll_frame, textvariable=entry_price_other_drink_var, width=8)
entry_price_other_drink.place(x=190, y=479)


#==========================QUANTITY OPTIONS (FOOD)================================
quantity_list = list(range(0, 21)) #Creates a list from 0-20

food_qty_opt_var1 = StringVar() # Create a string variable to store the selected quantity
food_qty_opt_var1.set(quantity_list[0]) # Set the initial value to the first item in the quantity list
food_qty_opt1 = OptionMenu(food_scroll_frame, food_qty_opt_var1, *quantity_list) # Create an OptionMenu widget for selecting quantities
food_qty_opt1.configure(bg='#4B969B', font=("arial", 7), fg='white') # Customize the appearance
food_qty_opt1.place(x=110, y=19) # Set the position within the parent widget

food_qty_opt_var2 = StringVar()
food_qty_opt_var2.set(quantity_list[0])
food_qty_opt2 = OptionMenu(food_scroll_frame, food_qty_opt_var2, *quantity_list)
food_qty_opt2.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt2.place(x=110, y=85)

food_qty_opt_var3 = StringVar()
food_qty_opt_var3.set(quantity_list[0])
food_qty_opt3 = OptionMenu(food_scroll_frame, food_qty_opt_var3, *quantity_list)
food_qty_opt3.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt3.place(x=110, y=151)

food_qty_opt_var4 = StringVar()
food_qty_opt_var4.set(quantity_list[0])
food_qty_opt4 = OptionMenu(food_scroll_frame, food_qty_opt_var4, *quantity_list)
food_qty_opt4.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt4.place(x=110, y=217)

food_qty_opt_var5 = StringVar()
food_qty_opt_var5.set(quantity_list[0])
food_qty_opt5 = OptionMenu(food_scroll_frame, food_qty_opt_var5, *quantity_list)
food_qty_opt5.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt5.place(x=110, y=283)

food_qty_opt_var6 = StringVar()
food_qty_opt_var6.set(quantity_list[0])
food_qty_opt6 = OptionMenu(food_scroll_frame, food_qty_opt_var6, *quantity_list)
food_qty_opt6.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt6.place(x=110, y=349)

food_qty_opt_var7 = StringVar()
food_qty_opt_var7.set(quantity_list[0])
food_qty_opt7 = OptionMenu(food_scroll_frame, food_qty_opt_var7, *quantity_list)
food_qty_opt7.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt7.place(x=110, y=415)

food_qty_opt_var8 = StringVar()
food_qty_opt_var8.set(quantity_list[0])
food_qty_opt8 = OptionMenu(food_scroll_frame, food_qty_opt_var8, *quantity_list)
food_qty_opt8.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt8.place(x=110, y=481)

food_qty_opt_var9 = StringVar()
food_qty_opt_var9.set(quantity_list[0])
food_qty_opt9 = OptionMenu(food_scroll_frame, food_qty_opt_var9, *quantity_list)
food_qty_opt9.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt9.place(x=110, y=547)

food_qty_opt_var10 = StringVar()
food_qty_opt_var10.set(quantity_list[0])
food_qty_opt10 = OptionMenu(food_scroll_frame, food_qty_opt_var10, *quantity_list)
food_qty_opt10.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt10.place(x=110, y=613)

food_qty_opt_var11 = StringVar()
food_qty_opt_var11.set(quantity_list[0])
food_qty_opt11 = OptionMenu(food_scroll_frame, food_qty_opt_var11, *quantity_list)
food_qty_opt11.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt11.place(x=110, y=679)

food_qty_opt_var12 = StringVar()
food_qty_opt_var12.set(quantity_list[0])
food_qty_opt12 = OptionMenu(food_scroll_frame, food_qty_opt_var12, *quantity_list)
food_qty_opt12.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt12.place(x=110, y=745)

food_qty_opt_var13 = StringVar()
food_qty_opt_var13.set(quantity_list[0])
food_qty_opt13 = OptionMenu(food_scroll_frame, food_qty_opt_var13, *quantity_list)
food_qty_opt13.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt13.place(x=110, y=811)

food_qty_opt_var14 = StringVar()
food_qty_opt_var14.set(quantity_list[0])
food_qty_opt14 = OptionMenu(food_scroll_frame, food_qty_opt_var14, *quantity_list)
food_qty_opt14.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt14.place(x=110, y=877)

food_qty_opt_var15 = StringVar()
food_qty_opt_var15.set(quantity_list[0])
food_qty_opt15 = OptionMenu(food_scroll_frame, food_qty_opt_var15, *quantity_list)
food_qty_opt15.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt15.place(x=110, y=943)

food_qty_opt_var16 = StringVar()
food_qty_opt_var16.set(quantity_list[0])
food_qty_opt16 = OptionMenu(food_scroll_frame, food_qty_opt_var16, *quantity_list)
food_qty_opt16.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt16.place(x=110, y=1009)

food_qty_opt_var17 = StringVar()
food_qty_opt_var17.set(quantity_list[0])
food_qty_opt17 = OptionMenu(food_scroll_frame, food_qty_opt_var17, *quantity_list)
food_qty_opt17.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt17.place(x=275, y=19)

food_qty_opt_var18 = StringVar()
food_qty_opt_var18.set(quantity_list[0])
food_qty_opt18 = OptionMenu(food_scroll_frame, food_qty_opt_var18, *quantity_list)
food_qty_opt18.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt18.place(x=275, y=85)

food_qty_opt_var19 = StringVar()
food_qty_opt_var19.set(quantity_list[0])
food_qty_opt19 = OptionMenu(food_scroll_frame, food_qty_opt_var19, *quantity_list)
food_qty_opt19.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt19.place(x=275, y=151)

food_qty_opt_var20 = StringVar()
food_qty_opt_var20.set(quantity_list[0])
food_qty_opt20 = OptionMenu(food_scroll_frame, food_qty_opt_var20, *quantity_list)
food_qty_opt20.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt20.place(x=275, y=217)

food_qty_opt_var21 = StringVar()
food_qty_opt_var21.set(quantity_list[0])
food_qty_opt21 = OptionMenu(food_scroll_frame, food_qty_opt_var21, *quantity_list)
food_qty_opt21.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt21.place(x=275, y=283)

food_qty_opt_var22 = StringVar()
food_qty_opt_var22.set(quantity_list[0])
food_qty_opt22 = OptionMenu(food_scroll_frame, food_qty_opt_var22, *quantity_list)
food_qty_opt22.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt22.place(x=275, y=349)

food_qty_opt_var23 = StringVar()
food_qty_opt_var23.set(quantity_list[0])
food_qty_opt23 = OptionMenu(food_scroll_frame, food_qty_opt_var23, *quantity_list)
food_qty_opt23.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt23.place(x=275, y=415)

food_qty_opt_var24 = StringVar()
food_qty_opt_var24.set(quantity_list[0])
food_qty_opt24 = OptionMenu(food_scroll_frame, food_qty_opt_var24, *quantity_list)
food_qty_opt24.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt24.place(x=275, y=481)

food_qty_opt_var25 = StringVar()
food_qty_opt_var25.set(quantity_list[0])
food_qty_opt25 = OptionMenu(food_scroll_frame, food_qty_opt_var25, *quantity_list)
food_qty_opt25.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt25.place(x=275, y=547)

food_qty_opt_var26 = StringVar()
food_qty_opt_var26.set(quantity_list[0])
food_qty_opt26 = OptionMenu(food_scroll_frame, food_qty_opt_var26, *quantity_list)
food_qty_opt26.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt26.place(x=275, y=613)

food_qty_opt_var27 = StringVar()
food_qty_opt_var27.set(quantity_list[0])
food_qty_opt27 = OptionMenu(food_scroll_frame, food_qty_opt_var27, *quantity_list)
food_qty_opt27.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt27.place(x=275, y=679)

food_qty_opt_var28 = StringVar()
food_qty_opt_var28.set(quantity_list[0])
food_qty_opt28 = OptionMenu(food_scroll_frame, food_qty_opt_var28, *quantity_list)
food_qty_opt28.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt28.place(x=275, y=745)

food_qty_opt_var29 = StringVar()
food_qty_opt_var29.set(quantity_list[0])
food_qty_opt29 = OptionMenu(food_scroll_frame, food_qty_opt_var29, *quantity_list)
food_qty_opt29.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt29.place(x=275, y=811)

food_qty_opt_var30 = StringVar()
food_qty_opt_var30.set(quantity_list[0])
food_qty_opt30 = OptionMenu(food_scroll_frame, food_qty_opt_var30, *quantity_list)
food_qty_opt30.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt30.place(x=275, y=877)

food_qty_opt_var31 = StringVar()
food_qty_opt_var31.set(quantity_list[0])
food_qty_opt31 = OptionMenu(food_scroll_frame, food_qty_opt_var31, *quantity_list)
food_qty_opt31.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt31.place(x=275, y=943)

food_qty_opt_var32 = StringVar()
food_qty_opt_var32.set(quantity_list[0])
food_qty_opt32 = OptionMenu(food_scroll_frame, food_qty_opt_var32, *quantity_list)
food_qty_opt32.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt32.place(x=275, y=1009)



food_qty_opt_other_var = StringVar()
food_qty_opt_other_var.set(quantity_list[0])
food_qty_opt_other = OptionMenu(food_scroll_frame, food_qty_opt_other_var, *quantity_list)
food_qty_opt_other.configure(bg='#4B969B', font=("arial", 7), fg='white')
food_qty_opt_other.place(x=254, y=1067)

#=========================QUANTITY OPTIONS (DRINK)===================================


drink_qty_opt_var1 = StringVar()
drink_qty_opt_var1.set(quantity_list[0])
drink_qty_opt1 = OptionMenu(drink_scroll_frame, drink_qty_opt_var1, *quantity_list)
drink_qty_opt1.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt1.place(x=110, y=19)

drink_qty_opt_var2 = StringVar()
drink_qty_opt_var2.set(quantity_list[0])
drink_qty_opt2 = OptionMenu(drink_scroll_frame, drink_qty_opt_var2, *quantity_list)
drink_qty_opt2.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt2.place(x=110, y=85)

drink_qty_opt_var3 = StringVar()
drink_qty_opt_var3.set(quantity_list[0])
drink_qty_opt3 = OptionMenu(drink_scroll_frame, drink_qty_opt_var3, *quantity_list)
drink_qty_opt3.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt3.place(x=110, y=151)

drink_qty_opt_var4 = StringVar()
drink_qty_opt_var4.set(quantity_list[0])
drink_qty_opt4 = OptionMenu(drink_scroll_frame, drink_qty_opt_var4, *quantity_list)
drink_qty_opt4.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt4.place(x=110, y=217)

drink_qty_opt_var5 = StringVar()
drink_qty_opt_var5.set(quantity_list[0])
drink_qty_opt5 = OptionMenu(drink_scroll_frame, drink_qty_opt_var5, *quantity_list)
drink_qty_opt5.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt5.place(x=110, y=283)

drink_qty_opt_var6 = StringVar()
drink_qty_opt_var6.set(quantity_list[0])
drink_qty_opt6 = OptionMenu(drink_scroll_frame, drink_qty_opt_var6, *quantity_list)
drink_qty_opt6.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt6.place(x=110, y=349)

drink_qty_opt_var7 = StringVar()
drink_qty_opt_var7.set(quantity_list[0])
drink_qty_opt7 = OptionMenu(drink_scroll_frame, drink_qty_opt_var7, *quantity_list)
drink_qty_opt7.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt7.place(x=110, y=415)

drink_qty_opt_var8 = StringVar()
drink_qty_opt_var8.set(quantity_list[0])
drink_qty_opt8 = OptionMenu(drink_scroll_frame, drink_qty_opt_var8, *quantity_list)
drink_qty_opt8.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt8.place(x=275, y=19)

drink_qty_opt_var9 = StringVar()
drink_qty_opt_var9.set(quantity_list[0])
drink_qty_opt9 = OptionMenu(drink_scroll_frame, drink_qty_opt_var9, *quantity_list)
drink_qty_opt9.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt9.place(x=275, y=85)

drink_qty_opt_var10 = StringVar()
drink_qty_opt_var10.set(quantity_list[0])
drink_qty_opt10 = OptionMenu(drink_scroll_frame, drink_qty_opt_var10, *quantity_list)
drink_qty_opt10.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt10.place(x=275, y=151)

drink_qty_opt_var11 = StringVar()
drink_qty_opt_var11.set(quantity_list[0])
drink_qty_opt11 = OptionMenu(drink_scroll_frame, drink_qty_opt_var11, *quantity_list)
drink_qty_opt11.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt11.place(x=275, y=217)

drink_qty_opt_var12 = StringVar()
drink_qty_opt_var12.set(quantity_list[0])
drink_qty_opt12 = OptionMenu(drink_scroll_frame, drink_qty_opt_var12, *quantity_list)
drink_qty_opt12.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt12.place(x=275, y=283)

drink_qty_opt_var13 = StringVar()
drink_qty_opt_var13.set(quantity_list[0])
drink_qty_opt13 = OptionMenu(drink_scroll_frame, drink_qty_opt_var13, *quantity_list)
drink_qty_opt13.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt13.place(x=275, y=349)

drink_qty_opt_var14 = StringVar()
drink_qty_opt_var14.set(quantity_list[0])
drink_qty_opt14 = OptionMenu(drink_scroll_frame, drink_qty_opt_var14, *quantity_list)
drink_qty_opt14.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt14.place(x=275, y=415)


drink_qty_opt_other_var = StringVar()
drink_qty_opt_other_var.set(quantity_list[0])
drink_qty_opt_other = OptionMenu(drink_scroll_frame, drink_qty_opt_other_var, *quantity_list)
drink_qty_opt_other.configure(bg='#4B969B', font=("arial", 7), fg='white')
drink_qty_opt_other.place(x=254, y=475)

#==============================MISC============================

# Create a 'Total' button with specific attributes and link it to the total_sales function
total_btn = tk.Button(text="Total", width=17, fg='#CA6764', bg='#B2D4BB', command=lambda: total_sales()) # Command=lambda was used to create one line function which will be executed when clicked
total_btn.place(x=900, y=600)

# Create a 'Receipt' button with specific attributes and link it to the print_receipt function
receipt_btn = tk.Button(text="Receipt", width=17, fg='#CA6764', bg='#B2D4BB', command=lambda: print_receipt())
receipt_btn.place(x=1040, y=600)

# Create a 'Reset' button with specific attributes and link it to the reset_sales function
reset_btn = tk.Button(text="Reset", width=17, fg='#CA6764', bg='#B2D4BB', command=lambda: reset_sales())
reset_btn.place(x=900, y=630)

# Create an 'EXIT' button with specific attributes and link it to the exit_program function
exit_btn = tk.Button(text="EXIT", width=17, fg='#CA6764', bg='#B2D4BB', command=lambda: exit_program())
exit_btn.place(x=1040, y=630)


#=======================COST ENTRIES==================================

# Cost of food label
label_cost_food = Label(text="Cost of Food: ", font=("Arial", 10, "bold"), bg=color, fg='white')
label_cost_food.place(x=817, y=18)

# Cost of food entry box
entry_cost_food_var = StringVar()
entry_cost_food = Entry(textvariable=entry_cost_food_var, width=10)
entry_cost_food.place(x=920, y=20)

# Cost of drink label
label_cost_drink = Label(text="Cost of Drink: ", font=("Arial", 10, "bold"), bg=color, fg='white')
label_cost_drink.place(x=994, y=18)

# Cost of drink entry box
entry_cost_drink_var = StringVar()
entry_cost_drink = Entry(textvariable=entry_cost_drink_var, width=10)
entry_cost_drink.place(x=1100, y=20)

# Total cost label
total = Label(text="Total Cost:", font=("Arial", 10, "bold"), bg=color, fg='white')
total.place(x=1010, y=63)

# Total cost entry box
total_var = StringVar()
total_entry = Entry(textvariable=total_var, width=10)
total_entry.place(x=1100, y=65)


#==============================RECEIPT FRAME===============================

# Mini receipt box
receipt = tk.Text(borderwidth=5, width=32, height=30)
receipt.place(x=900, y=100)


#============================DATE AND TIME==================================

def my_time():
    time_string = strftime('%x \t          %H:%M:%S %p')    # Get the current time in the specified format
    l1.config(text=time_string) # Configure the text of label l1 with the current time 
    l1.after(1000,my_time)  # Schedule the my_time function to be called after 1000 milliseconds (1 second)

l1= tk.Label(receipt, font=('Arial',14), bg='white')
l1.place(x=1, y=1)


#===============================CALCULATOR============================

calc_entry_var1 = StringVar() # Create a StringVar to store the entry value

# Create an Entry widget for input
calc_entry = Entry(bottom_frame, textvariable=calc_entry_var1, width=44, font=("arial", 14,'bold'))
calc_entry.place(x=305, y=23)

# Create buttons for digits 1 to 9 and 0, each linked to a corresponding function
calc_btn1 = tk.Button(bottom_frame, text="1", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_one())
calc_btn1.place(x=305, y=63)

calc_btn2 = tk.Button(bottom_frame, text="2", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_two())
calc_btn2.place(x=405, y=63)

calc_btn3 = tk.Button(bottom_frame, text="3", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_three())
calc_btn3.place(x=505, y=63)

calc_btn4 = tk.Button(bottom_frame, text="4", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_four())
calc_btn4.place(x=605, y=63) 

calc_btn5 = tk.Button(bottom_frame, text="5", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_five())
calc_btn5.place(x=705, y=63)

calc_btn6 = tk.Button(bottom_frame, text="6", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_six())
calc_btn6.place(x=305, y=103)

calc_btn7 = tk.Button(bottom_frame, text="7", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_seven())
calc_btn7.place(x=405, y=103)

calc_btn8 = tk.Button(bottom_frame, text="8", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_eight())
calc_btn8.place(x=505, y=103)

calc_btn9 = tk.Button(bottom_frame, text="9", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_nine())
calc_btn9.place(x=605, y=103)

calc_btn0 = tk.Button(bottom_frame, text="0", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_zero())
calc_btn0.place(x=705, y=103)

# Create operator buttons (+, x, -, ÷) with corresponding command functions
calc_btn_plus = tk.Button(bottom_frame, text="+", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_plus())
calc_btn_plus.place(x=305, y=143)

calc_btn_mult = tk.Button(bottom_frame, text="x", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_mult())
calc_btn_mult.place(x=405, y=143)

calc_btn_minus = tk.Button(bottom_frame, text="-", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_minus())
calc_btn_minus.place(x=505, y=143)

calc_btn_div = tk.Button(bottom_frame, text="÷", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_div())
calc_btn_div.place(x=605, y=143)

# Create a clear button with the command to clear the entry
calc_btn_clear = tk.Button(bottom_frame, text="C", width=14, height=2, bg='#B2D4BB', font=("arial", 7,'bold'), command=lambda: button_clear())
calc_btn_clear.place(x=705, y=143)

# Create an equals button with the command to perform the calculation
equals_to_button = tk.Button(bottom_frame, text="=", width=5, height=4, bg='#B2D4BB', font=("arial", 15), command=lambda: button_equals())
equals_to_button.place(x=805, y=64)


#===================================LOGO====================================

logo = Image.open("C:\VSCODE\My codes (Python)\canteen project\logo.png") # Open the image file located at the specified path
resize_logo = logo.resize((200, 200)) # Resize the logo image
img = ImageTk.PhotoImage(resize_logo) # Convert the resized image to a Tkinter-compatible PhotoImage
panel = Label(image = img, bg=color) # Create a Tkinter Label widget to display the image
panel.image = img  # Attach the PhotoImage to the Label widget
panel.place(x=40,y=580) # Place the image at the given coordinates

# Call the my_time function to start updating the time label
my_time() 

# Runs the Tkinter event loop
root.mainloop() 