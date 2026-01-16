#SQL qeries for tables
vehicule_list_q = """CREATE TABLE IF NOT EXISTS vehicle_list (
    plate_number VARCHAR(100) PRIMARY KEY,
    brand VARCHAR(100),
    model VARCHAR(150),
    vehicle_year INT,
    status ENUM('active',  'deleted') DEFAULT 'active'
    );
        """

fuel_tracking_q = """CREATE TABLE IF NOT EXISTS fuel_tracking (
    operation_id INT AUTO_INCREMENT PRIMARY KEY,
    plate_number VARCHAR(100),
    date VARCHAR(100),
    quantity INT,
    odometer INT,
    status ENUM('active',  'deleted') DEFAULT 'active',
    FOREIGN KEY (plate_number) REFERENCES vehicle_list(plate_number)
);
"""

service_list_q="""CREATE TABLE IF NOT EXISTS service_list (
    operation_id INT AUTO_INCREMENT PRIMARY KEY,
    plate_number VARCHAR(100),
    
    service_type VARCHAR(150),
    price INT,
    service_date VARCHAR(100),
    status ENUM('active',  'deleted') DEFAULT 'active',
    FOREIGN KEY (plate_number) REFERENCES vehicle_list(plate_number)
);
"""

#SQL for vehicle

vehicle_q= """INSERT INTO vehicle_list (plate_number, brand, model, vehicle_year)
        VALUES (%s, %s, %s, %s)
        """
service_q = """ INSERT INTO service_list (plate_number,service_type, price, service_date)
                VALUES (%s, %s, %s, %s)"""
select_q= "SELECT * FROM service_list WHERE plate_number = %s AND status = 'active'"
update_v_q = """UPDATE vehicle_list
            SET brand =%s,
            model =%s,
            vehicle_year =%s
            WHERE plate_number = %s"""
select2_q = """SELECT EXISTS(
                SELECT 1
                FROM vehicle_list
                WHERE plate_number = %s 
                AND status = 'active') AS exists_flag"""
update_state_q = """
                UPDATE vehicle_list
                SET status = "deleted"
                WHERE plate_number = %s 
                """                    
update_service_q = """
                    UPDATE service_list
                    SET service_type =%s,
                    price =%s,
                    plate_number = %s,
                    service_date =%s
                    WHERE operation_id = %s
                    """
select3_q = """
                    SELECT EXISTS(
                        SELECT 1
                        FROM service_list
                        WHERE plate_number = %s 
                        AND status = 'active') AS exists_flag
                    """
update_state2_q = """
                        UPDATE service_list
                        SET status = "deleted"
                        WHERE operation_id = %s 
                        """
odo_q = """
                SELECT date, odometer
                FROM fuel_tracking
                WHERE plate_number = %s
                AND status = 'active'
                ORDER BY date DESC, odometer DESC
                LIMIT 1
                """
fuel_q=""" INSERT INTO fuel_tracking (plate_number, date, quantity, odometer)
                    VALUES (%s, %s, %s, %s)
                    """
update_fuel_q = """
                        UPDATE fuel_tracking
                        SET status = "deleted"
                        WHERE operation_id = %s 
                        """
fuel_select_q="SELECT * FROM fuel_tracking WHERE plate_number = %s AND status = 'active'"
select4_q = """
                    SELECT EXISTS(
                        SELECT 1
                        FROM fuel_tracking
                        WHERE plate_number = %s 
                        AND status = 'active') AS exists_flag
                    """