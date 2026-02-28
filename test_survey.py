from survey import AnonymousSurvey

def test_store_single_response():
    """Testing the response"""
    question = "What is your Favorite Language?"
    language_survey = AnonymousSurvey(question)
    language_survey.store_response('Python')
    assert "Python" in language_survey.response
    
def test_store_three_response():
    """Testing multiple respones"""
    question = "What are your favorite language"
    language_survey= AnonymousSurvey(question)
    responses= ['C', "C++", "Javascript"]
    for response in responses:
        language_survey.store_response(response)
    
    for response in responses:
        assert response in language_survey.response