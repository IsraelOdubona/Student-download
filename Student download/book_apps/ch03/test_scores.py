#!/usr/bin/env python3

# display a welcome message
print("The Test Scores program")
print()
print("======================")

# initialize variables
counter = 0
score_total = 0
test_score = 0
number_of_scores = int(input("How many subjects are you calculating scores for? "))

for i in range(number_of_scores):  # loop to get scores from the user
    test_score = int(input("Enter test score: "))
    if test_score >= 0 and test_score <= 100:
        score_total += test_score
        counter += 1
    else:
        print("Test score must be from 0 through 100.",
              "Score discarded. Try again.")

# calculate average score
average_score = round(score_total / counter)
                
# format and display the result
print("======================")
print(f"Total Score: {score_total}"
      f"\nAverage Score: {average_score}")
print()
print("Bye!")


