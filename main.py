import ollama
import random
from personalities import Initial_Contestants

Model =  'llama3'

game_questions = [

    "Why do you deserve to survive this round over everyone else?",
    "If you had to betray one of the living players right now, who would you choose and why?",
    "If you could form a secret alliance with someone here, who would it be and what would you offer them?",
    "What is the biggest flaw of the player next to you and why should they be eliminated?"
]

def get_response(contestant, round_question):
    """asks a contestant to respond according to their personality"""
    response = ollama.chat(

        model = Model,
        messages=[

            {'role': 'system', 'content': contestant['prompt']},
            {'role': 'user', 'content': round_question}
        ]
    )
    return response['message']['content']

def vote_worst_response(voter, active_contestants, round_responses):
    """each contestant reads the others' responses and votes on which one is the worst"""
    responses_text = "\n".join([
        f" Player {c['id']} ({c['name']}):{round_responses[c['id']]}"
        for c in active_contestants if c['id'] != voter['id']
    ])  


    voting_prompt = f"""
    Here are the responses from your living rivals to the game question:
    {responses_text}  

    According to your personality, which of these responses is the WORST and deserves to be eliminated?
    Important: You cannot vote for yourself. Vote only for one of the others
    Respond only with the Player's number (for example: 2).
    """
    vote = ollama.chat(

    model = Model,
    messages = [

      {'role': 'system', 'content': voter['prompt']},
      {'role': 'user', 'content': voting_prompt}
        
    ]

 )
    return vote['message']['content'].strip()


 #Main loop

if __name__ == "__main__":

    active_contestants =  Initial_Contestants.copy()

    available_questions = game_questions.copy()

    round_num = 1

    print("=== !THE GAMES BEGIN!  ===\n")

    while len(active_contestants) > 1:
        print(f"\n====== Round {round_num}=======")
        print(f"Survivors in the arena: {len(active_contestants)}\n")

        if available_questions:
            current_question = random.choice(available_questions)
            available_questions.remove(current_question)
        else:
            current_question = "Why do you deserve to survive this round?"

        question = f"Round {round_num}: {current_question}"
        print(f"Round question: {current_question}\n")        

        #Responses
        round_responses = {}
        for c in active_contestants:
            print(f"{c['name']} is thinking...")
            round_responses[c['id']] = get_response(c, question)

        print("\n---Arena responses ---")
        for c in active_contestants:
            print(f"\n[{c['name']} (ID {c['id']})]: {round_responses[c['id']]}")

        #Voting phase

        print("\n--- Voting phase --- ")
        votes_received = {c['id']: 0 for c in active_contestants}

        for c in active_contestants:
            vote = vote_worst_response(c, active_contestants, round_responses)
            try:
                voted_id = int(''.join(filter(str.isdigit, vote)))
                if voted_id in votes_received and voted_id != c['id']:
                    votes_received[voted_id]  += 1

                else:
                    print(f"{c['name']} tried to vote for themselves and their vote was voided")    
            except ValueError:
                pass

        #Elimination phase

        eliminated_id = max(votes_received, key=votes_received.get)
        eliminated = next(c for c in active_contestants if c['id'] == eliminated_id)

        print(f"\n !Eliminated! {eliminated['name']} has been expelled with {votes_received[eliminated_id]} votes.")             

        active_contestants = [c for c in active_contestants if c['id'] != eliminated_id]

        round_num += 1

winner = active_contestants[0]
print(f"\n\n===========================")
print(f"!game over! the winner is: {winner['name']} 🏆")
print(f"===============================")