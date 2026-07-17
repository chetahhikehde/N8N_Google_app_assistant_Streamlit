import streamlit as st
import requests

# create the title for the page
st.title("Tumhara Personal Assistant!")

# add subheader
st.subheader("This is your agent speaking , whats the task sir?")

# create a list of what your assistant can do
st.markdown("""
            🧠 Gyaan Ki Dukaan: Duniya bhar ke random sawal? Shoot karo! I've got all the answers. (Basically, I'm your personal Google, but cooler).

            📅 Koi date hai kya?: Meetings fix karni ho ya dates yaad rakhni ho, I'll schedule it like a pro. Tum bas time pe pahunch jana!

            📧 To view Emails no need to go on Gmail: Lambe boring emails padhne ka time nahi? Main padh ke mast summary nikal dunga, aur zaroorat padi toh ek solid reply bhi chipka dunga.

            ✅ To-Do-do-do-do-do(Mario_track): Tumhare saare pending tasks ki zimmedari meri. Main track karunga, taaki tum aaram se procrastinate... I mean, focus kar sako.

            📝 Speedy Munshi: Dimaag mein koi random million-dollar idea aaya? Fatafat batao, main chupchaap notes bana ke save kar lunga before your brain deletes it.

            💸 Tumhara Personal CA: Kahan udh gaye saare paise? Saara kharcha aur budget main track karunga, taaki mahine ke end mein doston ko "bhai 500 Paytm karde" na bolna pade.
            """)

# add chats subheader
st.subheader("Irshaad...uUHHm : Chat with your persnal assistant (In Serious Tone).")

# create a session state for message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show the messages in chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# create a chat input box
user_message = st.chat_input()

      
# if user sends a message
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        # append the user message to message history
        st.session_state.messages.append({"role": "user", "content": user_message})
    
    # send the user message to the n8n webhook
    response = requests.post(
        "https://chetah.app.n8n.cloud/webhook/3c2bd09d........",  # replace with your n8n webhook URL
        json={"message": user_message}
    )
    
    # get the AI response from webhook
    ai_response = response.json()[0]["output"]
    
    # display the AI response in chat
    with st.chat_message("assistant"):
        st.markdown(ai_response)
        # append the AI response to message history
        st.session_state.messages.append({"role": "assistant", "content": ai_response})