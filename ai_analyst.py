from ai_engine import generate_pandas_code


def analyze_question(question, df):

    try:

        code = generate_pandas_code(
            question,
            df
        )

        local_scope = {"df": df}

        exec(code, {}, local_scope)

        result = local_scope["result"]

        return result

    except Exception as e:

        return f"AI Error:\n\n{e}"
        