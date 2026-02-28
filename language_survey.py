from survey import AnonymousSurvey
# Define a question and make a survey
question ="what language did you first learn to speak"
language_survey= AnonymousSurvey(question)

# show the question and store response to the question
language_survey.show_question()
print("Enter 'q' at any time to quit. \n")
while True:
    response = input("Language: ")
    if response =='q':
        break
    language_survey.store_response(response)
    
# show the survey results
print("\nThank you for you time")
language_survey.show_results()