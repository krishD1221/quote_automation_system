#Quotes Automation System
This project is a comlete automation system built using Python.
It scrapes quotes from a website stores them in a database and serves the data through an API with automatic updates

##Features
-Scrapes quotes using playwright
-Stores data in SQLite database
-Prevents duplicate entries
-Provides API using Flask
-Supports filtering by author
-Supports keyword search
-Runs automatically using background scheduler

#API End points

##Get all quotes
/quotes
##Filter by author
/quotes?author=Albert Einstein

##Search quotes
/search?keyword=life

##Tech Stack
-Python
-Playwright
-SQLite
-Flask
-Threading(Scheduler)


##How it works
Scraper->Database->API->Scheduler

-Scraper collects data
-Database stores it
-API serves it
-Scheduler Updates DB automaticaly

##Run the project
bash 
python main.py