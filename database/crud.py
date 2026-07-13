from database.connection import get_connection
import bcrypt

# USER FUNCTIONS

def create_user(name, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    password_hash = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

    query = """
    INSERT INTO users(name, email, password_hash)
    VALUES(%s, %s, %s)
    """

    cursor.execute(query, (name, email, password_hash))

    conn.commit()

    user_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return user_id


def get_user_by_email(email):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM users
    WHERE email = %s
    """

    cursor.execute(query, (email,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


def verify_user(email, password):

    user = get_user_by_email(email)

    if not user:
        return None

    if bcrypt.checkpw(
        password.encode(),
        user["password_hash"].encode()
    ):
        return user

    return None

# CONVERSATION FUNCTIONS

def create_conversation(user_id, title="New Chat"):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO conversations(user_id, title)
    VALUES(%s, %s)
    """

    cursor.execute(query, (user_id, title))

    conn.commit()

    conversation_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return conversation_id

def get_conversation(conversation_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM conversations
    WHERE id = %s
    """

    cursor.execute(query, (conversation_id,))

    conversation = cursor.fetchone()

    cursor.close()
    conn.close()

    return conversation

def get_user_conversations(user_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM conversations
    WHERE user_id = %s
    ORDER BY updated_at DESC
    """

    cursor.execute(query, (user_id,))

    conversations = cursor.fetchall()

    cursor.close()
    conn.close()

    return conversations


def delete_conversation(conversation_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM conversations
    WHERE id = %s
    """

    cursor.execute(query, (conversation_id,))

    conn.commit()

    cursor.close()
    conn.close()

# MESSAGE FUNCTIONS

def save_message(conversation_id, role, content):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO messages(conversation_id, role, content)
    VALUES(%s, %s, %s)
    """

    cursor.execute(query, (conversation_id, role, content))

    update_query = """
    UPDATE conversations
    SET updated_at = CURRENT_TIMESTAMP
    WHERE id = %s
    """

    cursor.execute(update_query, (conversation_id,))

    conn.commit()

    cursor.close()
    conn.close()


def get_chat_history(conversation_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT role, content, created_at
    FROM messages
    WHERE conversation_id = %s
    ORDER BY created_at ASC
    """

    cursor.execute(query, (conversation_id,))

    history = cursor.fetchall()

    cursor.close()
    conn.close()

    return history