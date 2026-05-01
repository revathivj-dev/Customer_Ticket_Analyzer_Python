##############################Assignment Task Overview#####################################
#Project Title: Customer Support Ticket Analyser
'''Problem Statement
Customer support teams handle numerous service tickets daily. Analysing support tickets
helps identify common issues,customer sentiment, support quality, and areas for improvement.
In this project, you will build a Python-based Ticket Analysis System that 
stores, cleans, analyses, and extracts insights from customer support tickets.'''
############################################################################################

####################Functions for the Tasks#################

#Display tickets in formatted way
def display_tickets():

    # Print header
    print(f"{'Ticket_No':<10} {'Customer_Name  ':<12} {'Issue_Description':<50} {'Priority':<8}")
    print("-" * 90)

    # Print rows
    for i in range(len(ticket_data['Ticket_No'])):
        print(f"{ticket_data['Ticket_No'][i]:<10} {ticket_data['Customer_Name'][i]:<15} {ticket_data['Issue_Description'][i]:<50} {ticket_data['Priority'][i]:<8}")
       
    print("-" * 90)
    
# End display_tickets
def search_tickets(search_value, search_by="ticket_no"):
    '''Search_by can be 'ticket_no', 'issue', or 'priority'.'''
    indices = []

    if search_by == "ticket_no":
        if search_value in ticket_data['Ticket_No']:
            indices = [ticket_data['Ticket_No'].index(search_value)]
            return indices
        else:
            print(f"No ticket found with Ticket_No: {search_value}")
            return []

    elif search_by == "issue":
        # Case-insensitive keyword search in issue descriptions
        for i, desc in enumerate(ticket_data['Issue_Description']):
            if search_value.lower() in desc.lower():
                indices.append(i)
                
        if indices:
            return indices
        else:
            print(f"No ticket found with Issue_Description containing: {search_value}")
            return

    elif search_by == "priority":
        # Case-insensitive match for priority
        for i, pr in enumerate(ticket_data['Priority']):
            if pr.lower() == search_value.lower():
                indices.append(i)
        if indices:
            return indices 
        else:
            print(f"No tickets found with Priority: {search_value}")
            return

    else:
        print("Invalid search_by option. Use 'ticket_no', 'issue', or 'priority'.")
        return
#End search_ticckets

#Display Specific ticket
def display_specific_ticket(indices):
    """
    Display based on Ticket Number
    """
    # Display all matching tickets
    print("-" * 50)
    for index in indices:
        print(f"Ticket_No: {ticket_data['Ticket_No'][index]}")
        print(f"Customer_Name: {ticket_data['Customer_Name'][index]}")
        print(f"Issue_Description: {ticket_data['Issue_Description'][index]}")
        print(f"Priority: {ticket_data['Priority'][index]}")
        print("-" * 50)
# End display_specific_ticket

# Getting new tickets
def get_tickets():
    
    print("-" * 70)
    # Start ticket number from last + 1
    next_ticket_no = max(ticket_data['Ticket_No']) + 1
    indices = []

    print(f"-" *10, "Getting and Adding tickets to Ticket  Analyzer", "-" *10)
    
    #Input Error_handling
    while True:
        user_input= int(input("How many new tickets do you want to add?: "))
        if user_input == "":   # empty input
            print("Please enter a number, not blank.")
            continue
        try:
            ticket_count = int(user_input)
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    # Now you can safely use ticket_count
        
    #Getting Ticket_no's for adding(Auto_increment of ticket id)
    ticket_list = ticket_data['Ticket_No']
    
    for i in range(1,ticket_count+1):
        print(f"----------- Ticket {next_ticket_no} -----------")
        name = input("Customer Name: ").strip().title()
        issue = input("Issue Description: ").strip()
        
        # Validating Priority before appending
        while True:
            priority = input("Priority (High/Medium/Low): ").strip().capitalize()
            if priority in ["High", "Medium", "Low"]:
                break
            else:
                print("❌ Invalid priority. Please enter High, Medium, or Low.")
        
        # cleaning Issue_description before appending
        issue = clean_Text(issue)

        # Adding into a tuple 
        ticket_tuple = (len(ticket_list)+1, name, issue, priority)
        add_tickets(ticket_tuple)
        indices.append(next_ticket_no-1)
        next_ticket_no += 1
    #Display added tickets
    print("You have added", ticket_count, "tickets.")
    print(f"Tickets {indices} were added")
    display_specific_ticket(indices)
    return
#End_get_tickets

#Adding Tickets
def add_tickets(tup_data):
    
    ticket_list = ticket_data['Ticket_No']

    #Appending ticket from tuple data into Dictionary ticket_data
    #Incrementing 'Ticket_no'
    ticket_list.append(len(ticket_list)+1)
    
    ticket_data['Customer_Name'].append(tup_data[1])
    ticket_data['Issue_Description'].append(tup_data[2])
    ticket_data['Priority'].append(tup_data[3])
    print()
    print(f"Ticket {len(ticket_list)} added")
    print(ticket_data['Ticket_No'])
    print(ticket_data['Customer_Name'])
    print()

#End adding tickets

def clean_Text(text):
    
    # 1. Remove punctuation (.,!?-)
    for p in ".,!?-":
        text = text.replace(p, "")
    
    # 2. Convert multiple spaces → single space
    text = " ".join(text.split())
    
    # 3. Remove leading/trailing spaces
    text = text.strip()
    
    # 4. Convert text to lowercase
    text = text.lower()
    
    # 5. Replace slang/shorthand
    text = text.replace("ok", "okay")
    text = text.replace("okayay","okay")
    
    return text
#end clean_text

# Counting Priorities
def count_priorities():
    high_count = ticket_data['Priority'].count('High')
    medium_count = ticket_data['Priority'].count('Medium')
    low_count = ticket_data['Priority'].count('Low')
    print()
    print("Count Based on Priorities('High,Medium;Low'):")
    print("-" * 40)
    print("Number of High-priority tickets:", high_count)
    print("Number of Medium-priority tickets:", medium_count)
    print("Number of Low-priority tickets:", low_count)
    print("-" * 40)
    print()
# End count_priorities

#Long_issue_description
def long_issue_desc():
    issue_list = ticket_data['Issue_Description']
    long_issue_count = []
    for i in range(0,len(issue_list)):
        long_issue_count.append(len(issue_list[i].split()))

    large_num = max(long_issue_count)
    indices = [i for i, num in enumerate(long_issue_count) if num == large_num]
    print("-" * 50)
    print(f"The No. of tickets with Longest issue Description is/are: {len(indices)}")

    display_specific_ticket(indices)
      
# End long_issue_desc()

#Counting the tickets that containing given specific word
def count_tickets_with_word(word):
    indices = []
    word = word.lower()
    indices = search_tickets(word, search_by="issue")
    display_specific_ticket(indices)
    return len(indices)
        
# End count_tickets_with_word

# Unique_word_set
def unique_words():
    # Split into words and build a set of unique words
    print()
    print("-" *20, "The Unique words", "-" *20)
    print("-"*50)
    unique_words = set()
    issue_list = ticket_data['Issue_Description']
    for desc in issue_list:
        unique_words.update(desc.split())
    # Sort the words
    sorted_words = sorted(unique_words)
    # Display results

    print("Count of unique words:", len(sorted_words))
    print()
    cols = 3
    for i in range(0, len(sorted_words), cols):
        row = sorted_words[i:i+cols]
        # Pad with empty strings if fewer than 3 words remain
        while len(row) < cols:
            row.append("")
        print("{:<12} {:<12} {:<12}".format(*row))
    print("-"*50)
#End unique_words

#Sorting Tickets by priority
def sort_tickets_by_priority():
    # Zip together all ticket fields
    combined = list(zip(ticket_data['Ticket_No'],
                        ticket_data['Customer_Name'],
                        ticket_data['Issue_Description'],
                        ticket_data['Priority']))
    
    # Sort by Priority (High → Medium → Low)
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    combined.sort(key=lambda x: priority_order[x[3]])
    print()
    print("-"*23, "Tickets Sorted Based on Priority", "-" *23)
    print("-"*80)
    print(f"{'Ticket_No':<10} {'Customer_Name':<15} {'Issue_Description':<40} {'Priority':<6}")
    print("-"*80)
    for t in combined:
        print(f"{t[0]:<10} {t[1]:<15} {t[2]:<40} {t[3]:<8}")
    print("-"*80)
    print()

#End sorting_tickets_by priority

############################   Customer Support Ticket Analyzer  ########################################
# 
# Begin Program
# Task 1: Preloaded Tickets 

ticket_data = {
    'Ticket_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Customer_Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Rakesh', 'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],   
    'Issue_Description': [
        'Internet not working!!!', 'slow response, very poor service',
        'GREAT support! issue resolved.', 'okay... need help', 'not BAD but slow',
        'Excellent guidance, Very Helpful!', 'good support and good behaviour!',
        'Poor handling of technical issue', 'Satisfied. Could be better.',
        'Good service... quick response.'
    ],  
    'Priority': ['High', 'Low', 'High', 'Medium', 'Low', 'High', 'Medium', 'High', 'Low', 'Medium']
}

# Print the initial ticket data in a readable format.
print("The Initial Tickets are:\n")
print("~~~~~~~~~~~~~~~~~~~~~~~~")
display_tickets()

# Task 3: Text Cleaning for Issue Descriptions

# Getting Issue_Descriptions from ticket_data
issue_list = ticket_data['Issue_Description']
for i in range(0,len(issue_list)):
    cleaned_text = clean_Text(issue_list[i])
    issue_list[i] = cleaned_text
# Displaying tickets after cleaning Issue_Descriptions
print()
print("\nThe Cleaned descriptions are :")
display_tickets()

while True:
    print("###############################")
    print("Customer Support Ticket Analyzer")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("1. Add new tickets")
    print("2. Display tickets")
    print("3. Count priorities")
    print("4. Longest issue description ticket")
    print("5. Count unique words")
    print("6. Keyword based search(Issue Description only)")
    print("7. Issues with 'Good,Bad,Poor,Excellent' Description")
    print("8. Ticket_No based search(Ticket_No only)")
    print("9. Priority based search(High,Medium,Low)")
    print("10. Disply Priority based sorted Tickets")
    print("11.Exit")
    print("################################")

    choice = input("Enter your choice (1-11): ").strip()

    if choice == "1":
        # Task 2: Add More Tickets
        # Getting tickers from user and Appending new tickets to ticket_data
        get_tickets()                           
    elif choice == "2":
        # Displaying tickets after adding
        display_tickets()
    elif choice == "3":
        # Priority Analysis
        # Count priorities
        count_priorities()
    elif choice == "4":
        #Find the Ticket With the Longest Issue Description
        long_issue_desc()
    elif choice == "5":
        # Extract Unique Words Used
        unique_words()
    elif choice == "6":

        # Task 4: Keyword-Based Issue Insights
        print("-"*10,"Keyword based issue Insights:", "-" *10)
        print("-"*80)
        
        word = input("Enter the word to be searched: ").strip()
        word_count = 0
        word_count = count_tickets_with_word(word)
        print(f"\nNumber of tickets containing the given word {word} : ", word_count)
        print("-"*80)

    elif choice == "7":
        
        print("-"*10,"Keyword based issue Insights:", "-" *10)
        print("-"*80)
        print("\nNumber of tickets containing 'poor':", count_tickets_with_word("poor"))
        print("\nNumber of tickets containing 'good':", count_tickets_with_word("good"))
        print("\nNumber of tickets containing 'slow':", count_tickets_with_word("slow"))
        print("\nNumber of tickets containing 'excellent':", count_tickets_with_word("excellent"))
        print("-"*80)
    
    elif choice == "8":
        # Task 4: Search based on Ticket_no
        print("-"*10,"Search based on Ticket_No", "-" *10)
        print("-"*80)
        print("\nEnter the Ticket number to search: ")
        num = int(input()) # Getting index Number
        indices = [num-1]  # Detecting 1 since its only one index number
        display_specific_ticket(indices)
    
    # Task 5: Final Summary & Insights 
    elif choice == "9":
        # Priority-Based search
        print("-"*10,"Search based on Priority(High,Medium,Low)", "-" *10)
        print("-"*80)
        print("\nEnter the Priority to search(High,Medium,Low): ")
        pri = input()
        indices = []
        indices = search_tickets(pri, "priority")
        display_specific_ticket(indices)
    elif choice == "10":
        print("Sorting and displaying tickets by priorities")
        sort_tickets_by_priority()
    elif choice == "11":
        print("Exiting program... Goodbye!")
        break
    else:
        print("❌ Invalid choice. Please enter 1-11.")

#End Program
