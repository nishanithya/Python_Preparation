# import pickle

# filename = "game.pkl"

# def get_player_details():
#     name = input("Enter player name: ")
#     max_score = int(input("Enter maximum score: "))
#     country = list(input("Enter country separated by commas: ").split(","))
#     return (name, max_score, country)


# def write_file(filename, player_details):
#     with open(filename, 'wb') as f:
#         pickle.dump(player_details, f)


# def read_file(filename):
#     try:
#         with open(filename, 'rb') as f:
#             return pickle.load(f)
#     except FileNotFoundError:
#         print("File not found.")
#         return {}


# if __name__ == "__main__":
#     n = int(input("Enter number of players: "))
#     d = {}

#     for _ in range(n):
#         details = get_player_details()
#         d[details[0]] = {
#             'max_score': details[1],
#             'country': details[2]
#         }

#     write_file(filename, d)

#     player_data = read_file(filename)

#     for k, v in player_data.items():
#         print(f"Player Name: {k}, Details: {v}")




# import random  
  
# number_to_guess = random.randint(1, 30)  
# attempts = 0  
# max_attempts = 6    
# while attempts < max_attempts:  
#     try:  
#         guess = int(input(f"Attempt {attempts + 1}/{max_attempts}: Enter your guess: "))  
#         attempts += 1  
#         if guess < 1:  
#             raise ValueError("Guess must be at least 1.")  
#         if guess > 100:  
#             raise ValueError("Guess must be at most 100.")  
#         if guess < number_to_guess:  
#             print("Too low! Try again.")  
#         elif guess > number_to_guess:  
#             print("Too high! Try again.")  
#         else:  
#             print(f"Congrats  the guessed number {number_to_guess} in {attempts} attempts.")  
#             break  
#     except ValueError as e:  
#         print(e)  
# else:  
#     print(f"Sorry, the maximum number of attempts ({max_attempts}). The correct number was {number_to_guess}.")

# try:
#     with open('poem.txt','r') as f:
#         data= f.readlines()
       
    
#     for line in data[4:9]:
#         print(line)

#         print(data)
# except FileNotFoundError:
#     print('this file does not exist')




# digitcount = 0
# wordCount = 0
# try:
# with open("Poem.txt","r") as file:
# lines = file.readlines()
# for line in lines:
# digit = re.findall(r"\d+",line)
# words = re.findall(r"[A-Za-z]+",line)
        
#             digitcount += len(digit)
#             wordCount +=len(words)
# except FileNotFoundError:
#     print("File Not found")

# print("Total digits: ",digitcount)
# print("Total Words: ",wordCount)

    
try:
    num=int(input("Enter a number: "))
    deno=int(input("Enter next number: "))
    if num<0 or deno<0:
        raise ValueError("Negative numbers are not allowed.")
    result=num/deno
except ValueError as ve:
    print(f"ValueError: {ve}")
except ZeroDivisionError:
    print("ZeroDivisionError: Division by zero is not allowed.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print(f"The result of {num} divided by {deno} is {result}")
finally:
    print("Execution completed.")