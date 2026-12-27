import streamlit as st
from app.agent import process_request
from app.tools import send_email

st.title("SmartFlow AI Agent")
st.caption("Intelligent Request Classification & Email Routing")

if "result" not in st.session_state:
    st.session_state.result = None

request = st.chat_input("اكتب طلبك هنا...")

if request:
    with st.chat_message("user"):
        st.write(request)

    with st.spinner("Agent is analyzing..."):
        st.session_state.result = process_request(request)

if st.session_state.result:
    result = st.session_state.result

    with st.chat_message("assistant"):
        st.write("**Category:**", result["category"])
        st.write("**Priority:**", result["priority"])

        if result["email_draft"]:
            draft = result["email_draft"]

            st.write("**To:**", draft["to"])
            st.write("**Subject:**", draft["subject"])
            #st.text_area("Email Body", draft["body"], height=180)
            edited_body = st.text_area(
                "Email Body",
                value=draft["body"],
                height=180
                        )
            col1, col2 = st.columns(2)

            with col1:
                if st.button("✅ Approve & Send"):
                     #status = send_email(draft, True)
                     updated_draft = draft.copy()
                     updated_draft["body"] = edited_body
                     status = send_email(updated_draft, True)
                     st.success(status)
                     st.session_state.result = None

            with col2:
                if st.button("❌ Cancel"):
                    st.session_state.result = None
                    st.rerun()
        else:
            st.warning("No email draft was created.")