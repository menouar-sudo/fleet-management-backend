

from models_lvl_2 import get_input

from tabulate import tabulate
from db_lvl_2 import*
from models_lvl_2 import*
from repositories import*
#calling the class as db
db = DatabaseManager()

db.open_connection()

db.execute_query(vehicule_list_q)
db.execute_query(fuel_tracking_q)
db.execute_query(service_list_q)

db.close_connection() 


db.open_connection()


#menu  program 
print("\nWelcom to vehicle managing system  !!!!")
while True:
    
    print("\n******* Main Menu **********\nplease press :\n1- For vehicle window\n2- For service record window\n" \
    "3- For Fuel tracking window\nq- To quit the program\n")
    choice = get_input("choose what u wanna do:  ")
    if choice == "1":
        print("\nwindow of vehicle")
        while True:
            print("here u can Add, List, update or Delete vehicles ")
            while True :
                choice2 = get_input("press 1,2,3 or 4 for the previous choices:(5 to go back to menu)\n")
                if choice2 == "1" : 
                    print("adding")
                    try :vehicle1 = Vehicle.from_input().to_list()
                    except Exception as e:
                        print("\nAn error occurred:", e)
                    else:
                #### duplicater plate number error handeling ######
                        try : db.execute_query( vehicle_q,vehicle1)
                        except mysql.connector.IntegrityError as e:
                            print("\nDuplicate Plate Number detected!\nEnter another Vehicule!")
                        except NameError :
                            print("Re enter your vehicle!")
                        else:
                            print("\nVehicule added succesfully!!")
                elif choice2 == "2" :
                    print("listing")
                    try :
                        db.display_table("vehicle_list") 
                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                elif choice2 == "3":
                    print("updating")
                    print('you are now updating vehicule information:')
                    x = Vehicle.from_input().to_list()
                    db.execute_query(update_v_q,(x[1],x[2],x[3],x[0] ))
                    print('vehicle information updated successfully!\n')
                elif choice2 == "4" :
                    print("deleting")
                    deleted_vehicle = input ('Please enter the plate number of the vehicule u want to delete:\n')
                    result = db.fetch_all(select2_q, (deleted_vehicle,))
                    if result[0]["exists_flag"] == 1:          
                        db.execute_query(update_state_q,(deleted_vehicle,))
                        print("Vehicle delelted successfully ")
                    else:
                        print("Vehicle does not exist or already deleted.")
                elif choice2 == "5":
                    break
                else :
                    print("Please enter one of the given choices !!\n")
            break
    elif choice == "2" :
        print("window of services")
        while True:
            print("here u can Add, List, update or Delete Service Record ")
            while True :
                choice2 = get_input("press 1,2,3 or 4 for the previous choices:(5 to go back to menu)\n")
                if choice2 == "1" : 
                    print("adding")
                    while True:
                        service1= Service.from_input().to_list()
                        try :
                            price = int(service1[2])
                        except ValueError:
                            print("Price must be a number!!!")
                        else :
                            break
                    db.execute_query( service_q,service1)
                    print("Service Reccord Added Successfully")
                elif choice2 == "2" :
                    print("listing")
                    service_vehicle= input("Search by Plate Number:\n")
                    try :
                        rows = db.fetch_all(select_q,(service_vehicle,))
                        colalign = ["center"] * len(rows[0])
                        if rows:
                            print(tabulate(rows, headers="keys", tablefmt="grid",colalign=colalign))
                        else:
                            print("No services found.")
                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                elif choice2 == "3":
                    print("updating")
                    print('you are now updating service record information:')
                    service_vehicle= input('choose a vehicle :\n')
                    try :
                        rows = db.fetch_all(select_q,(service_vehicle,))
                        colalign = ["center"] * len(rows[0])
                        if rows:
                            print(tabulate(rows, headers="keys", tablefmt="grid",colalign=colalign))
                        else:
                            print("No services found.")
                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                    y= input("choose operation id :\n")
                    x = Service.from_input().to_list()
                    db.execute_query(update_service_q,(x[1],x[2],x[0],x[3],y ))
                    print('service record updated successfully!\n')
                elif choice2 == "4" :
                    print("deleting")
                    deleted_vehicle = input ('Please enter the plate number for the service u want to delete:\n')
                    try :
                        rows = db.fetch_all(select_q,(deleted_vehicle,))
                        colalign = ["center"] * len(rows[0])
                        if rows:
                            print(tabulate(rows, headers="keys", tablefmt="grid",colalign=colalign))
                        else:
                            print("No services found.")
                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                    result = db.fetch_all(select3_q, (deleted_vehicle,))
                    op_num = input("choose the operation_id u want to delete:\n")
                    if result[0]["exists_flag"] == 1:        
                        db.execute_query(update_state2_q,(op_num,))
                        print("Vehicle delelted successfully ")
                    else:
                        print("Vehicle does not exist or already deleted.")

                elif choice2 == "5":
                    break
                else :
                    print("Please enter one of the given choices !!\n")
            break
    elif choice == "3" :
        print("window of fuel tracking")
        while True:
            print("here u can Add, List or Delete fuel records.\n" \
            "Also u can see the average and total fuel consumption for each vehicle:  ")
            while True :
                choice2 = get_input("press 1,2,3,4 or 5 for the previous choices:(6 to go back to menu)\n")
                if choice2 == "1" : 
                    print("adding")
                    try :
                        fuel_record = Fuel.from_input().to_list()
                        result = db.fetch_all(select2_q, (fuel_record[0],))
                        if result[0]["exists_flag"] == 1:
                            print("✅ Active vehicle exists") 
                        else:
                            print("❌ Vehicle not found")
                        last = db.fetch_all(odo_q, (fuel_record[0],))
                        if last:
                            last_date = last[0]["date"]
                            last_odometer = last[0]["odometer"]
                            if fuel_record[1] < last_date:
                                print("❌ Date must be after the last fuel record.")
                                break
                            if int(fuel_record[3]) <= int(last_odometer):
                                print("❌ Odometer must be greater than the last value.")
                                break
                        db.execute_query(fuel_q,fuel_record)
                        print("Fuel Tracking Reccord Added Successfully")
                    except ValueError :
                        print("date must be YYYY-MM-DD\n")
                elif choice2 == "2" :
                    print("listing")
                    vehicle_fuel = input('fuel tracking record for vehicule : ')
                    try :
                        rows = db.fetch_all(fuel_select_q,(vehicle_fuel,))
                        colalign = ["center"] * len(rows[0])
                        if rows:
                            print(tabulate(rows, headers="keys", tablefmt="grid",colalign=colalign))
                        else:
                            print("No services found.")
                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                elif choice2 == "3":
                    print("deleting")
                    deleted_vehicle = input('vehicule u want to delete its fuel tracking record : ')
                    try :
                        rows = db.fetch_all(fuel_select_q,(vehicle_fuel,))
                        colalign = ["center"] * len(rows[0])
                        if rows:
                            print(tabulate(rows, headers="keys", tablefmt="grid",colalign=colalign))
                        else:
                            print("No services found.")

                    except IndexError as i:
                        print("Empty list, Try adding vehicules first!!")
                    op_num = input ('Please enter the operation_id for the fuel u want to delete:\n')
                    
                    result = db.fetch_all(select4_q, (deleted_vehicle,))
                    if result[0]["exists_flag"] == 1:   
                        db.execute_query(update_fuel_q,(op_num,))
                        print("Vehicle delelted successfully ")
                    else:
                        print("Vehicle does not exist or already deleted.")
                elif choice2 == "4" :
                    print("average")
                    avg = 0
                    vehicle_fuel = input('Average Fuel consumption for vehicule : ')
                    rows = db.fetch_all(fuel_select_q,(vehicle_fuel,))
                    for row in rows:
                        avg += row['quantity']

                    if rows:
                        avg /= len(rows)
                        print(f"Average fuel quantity: {avg:.2f}")
                    else:
                        print("No fuel records found.")
                elif choice2 == "5":
                    print('total')
                    total = 0
                    vehicle_fuel = input('Total Fuel consumption for vehicule : ')
                    rows = db.fetch_all(fuel_select_q,(vehicle_fuel,)) 
                    for row in rows:
                        total += row['quantity']
                    if rows:
                        print(f"Total fuel quantity: {total:.2f}")
                    else:
                        print("No fuel records found.")
                elif choice2 == "6":
                    break
                else :
                    print("Please enter one of the given choices !!\n")
            break

    db.close_connection() 
