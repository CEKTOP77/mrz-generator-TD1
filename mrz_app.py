import streamlit as st

def mrz_check_digit(data: str) -> str:
    values = {**{str(i): i for i in range(10)},
              **{chr(i + 55): i for i in range(10, 36)},
              '<': 0}
    weights = [7, 3, 1]
    total = sum(values.get(ch, 0) * weights[i % 3] for i, ch in enumerate(data))
    return str(total % 10)

def convert_date(date_str: str) -> str:
    if len(date_str) == 6:
        d, m, y = date_str[0:2], date_str[2:4], date_str[4:6]
        return y + m + d
    return date_str

def generate_mrz(lastname, firstname, doc_number, birth, expiry):
    birth = convert_date(birth)
    expiry = convert_date(expiry)
    doc_cd = mrz_check_digit(doc_number)
    birth_cd = mrz_check_digit(birth)
    expiry_cd = mrz_check_digit(expiry)
    line1 = f"IDD<<{doc_number.lower()}{doc_cd}".ljust(30, "<")[:30]
    base_line2 = f"{birth}{birth_cd}<" \
                 f"{expiry}{expiry_cd}D<<2108"
    temp_line2 = base_line2.ljust(29, "<")[:29]
    line3 = f"{lastname}<<{firstname}".ljust(30, "<")[:30]
    total_cd = mrz_check_digit(line1 + temp_line2 + line3)
    line2 = temp_line2 + total_cd
    return line1, line2[:30], line3, total_cd

st.set_page_config(page_title="MRZ Генератор (TD1, Германия)", layout="centered")
st.title("🪪 MRZ Генератор (Personalausweis TD1, Германия)")
st.markdown("Учебный пример структуры MRZ по стандарту ICAO 9303.")

lastname = st.text_input("Фамилия", value="Kuehnel")
firstname = st.text_input("Имя", value="gordon")
doc_number = st.text_input("Номер документа", value="l3h8hg5cy")
birth = st.text_input("Дата рождения (ДДММГГ)", value="261293")
expiry = st.text_input("Дата окончания (ДДММГГ)", value="120832")

if st.button("Сгенерировать MRZ"):
    line1, line2, line3, total_cd = generate_mrz(lastname, firstname, doc_number, birth, expiry)
    st.success("✅ MRZ успешно сгенерирован!")
    st.code(f"{line1}\n{line2}\n{line3}", language="text")
    st.text(f"Контрольная сумма MRZ: {total_cd}")

    st.markdown("### 💳 Предпросмотр ID-карты")
    st.markdown(
        f"""
        <div style="border:1px solid #999;background:#e0e0e0;padding:20px;width:540px;border-radius:8px;">
            <div style="background:#fff;padding:10px;font-family:Courier;">
                <pre style="font-weight:bold;margin:0;line-height:1.2em;">
{line1}
{line2}
{line3}
                </pre>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
