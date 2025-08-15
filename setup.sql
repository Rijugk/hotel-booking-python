CREATE TABLE details (
  Booking_no INT PRIMARY KEY,
  First_name VARCHAR(15) NOT NULL,
  Last_name VARCHAR(20) NOT NULL,
  Email_ID VARCHAR(30) NOT NULL,
  Contact_no BIGINT NOT NULL,
  Number_of_ppl INT NOT NULL,
  Check_in_date DATE NOT NULL,
  Check_out_date DATE NOT NULL
);

CREATE TABLE rooms (
  Booking_no INT NOT NULL,
  Room VARCHAR(20) NOT NULL,
  Price FLOAT NOT NULL,
  Date_of_Booking DATE NOT NULL,
  Mode_of_payment VARCHAR(15) NOT NULL,
  FOREIGN KEY (Booking_no) REFERENCES details(Booking_no)
);
