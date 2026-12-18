import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="RESTAURANT BOOKING",
    page_icon="🍽️"
)

# แสดงหัวข้อเว็บไซต์
st.title("🍽️ RESTAURANT BOOKING")
st.write("ระบบจองร้านอาหารออนไลน์")

st.divider()

# 1. สมัครสมาชิกและเข้าสู่ระบบ
st.subheader("1. สมัครสมาชิกและเข้าสู่ระบบ")

name = st.text_input("ชื่อผู้ใช้")
password = st.text_input("รหัสผ่าน", type="password")

if st.button("เข้าสู่ระบบ"):
    st.success("เข้าสู่ระบบสำเร็จ")

st.divider()

# 2. ค้นหาร้านอาหาร
st.subheader("2. ค้นหาร้านอาหาร")

search = st.text_input("ค้นหาชื่อร้านอาหาร")

restaurants = [
    "ร้านอาหารบ้านสวน",
    "ร้านชาบูบุฟเฟต์",
    "ร้าน Pizza House"
]

st.write("ร้านอาหารที่มีให้บริการ")
for restaurant in restaurants:
    if search.lower() in restaurant.lower():
        st.write("🍴", restaurant)

st.divider()

# 3. ดูรายละเอียดร้านอาหาร
st.subheader("3. ดูรายละเอียดร้านอาหาร")

restaurant = st.selectbox(
    "เลือกร้านอาหาร",
    restaurants
)

st.write("ชื่อร้าน:", restaurant)
st.write("เวลาเปิดบริการ: 10:00 - 22:00 น.")
st.write("สถานที่: จังหวัดลพบุรี")
st.write("เบอร์โทรศัพท์: 081-234-5678")

st.divider()

# 4. ตรวจสอบโต๊ะว่าง
st.subheader("4. ตรวจสอบโต๊ะว่าง")

table_type = st.selectbox(
    "เลือกประเภทโต๊ะ",
    ["โต๊ะ 2 ที่นั่ง", "โต๊ะ 4 ที่นั่ง", "โต๊ะ 6 ที่นั่ง"]
)

if st.button("ตรวจสอบโต๊ะว่าง"):
    st.success("มีโต๊ะว่าง สามารถจองได้")

st.divider()

# 5. จองโต๊ะ เลือกวันและเวลา
st.subheader("5. จองโต๊ะ เลือกวันและเวลา")

booking_date = st.date_input("เลือกวันที่จอง")

booking_time = st.selectbox(
    "เลือกเวลา",
    ["11:00", "12:00", "13:00", "17:00", "18:00", "19:00"]
)

quantity = st.number_input(
    "จำนวนโต๊ะ",
    min_value=1,
    max_value=5,
    value=1
)

st.divider()

# 6. ยืนยันหรือยกเลิกการจอง
st.subheader("6. ยืนยันหรือยกเลิกการจอง")

if st.button("ยืนยันการจอง"):
    st.success("ยืนยันการจองเรียบร้อยแล้ว")

if st.button("ยกเลิกการจอง"):
    st.warning("ยกเลิกการจองแล้ว")

st.divider()

# 7. ชำระเงินหรือมัดจำ
st.subheader("7. ชำระเงินหรือมัดจำ")

deposit = st.number_input(
    "จำนวนเงินมัดจำ (บาท)",
    min_value=0,
    value=100
)

payment = st.selectbox(
    "เลือกวิธีชำระเงิน",
    ["เงินสด", "โอนเงิน"]
)

if st.button("ยืนยันการชำระเงิน"):
    st.success("บันทึกข้อมูลการชำระเงินแล้ว")

st.divider()

# 8. ดูประวัติการจอง
st.subheader("8. ดูประวัติการจอง")

st.write("ชื่อร้าน:", restaurant)
st.write("วันที่จอง:", booking_date)
st.write("เวลา:", booking_time)
st.write("ประเภทโต๊ะ:", table_type)
st.write("จำนวนโต๊ะ:", quantity)

st.divider()

# 9. แจ้งเตือนสถานะการจอง
st.subheader("9. แจ้งเตือนสถานะการจอง")

st.info("🔔 สถานะการจอง: รอยืนยัน")
st.success("แจ้งเตือน: กรุณาตรวจสอบข้อมูลการจอง")

st.divider()

# 10. จัดการข้อมูลร้านอาหารโดยผู้ดูแลระบบ
st.subheader("10. จัดการข้อมูลร้านอาหารโดยผู้ดูแลระบบ")

admin = st.text_input("ชื่อผู้ดูแลระบบ")
new_restaurant = st.text_input("เพิ่มชื่อร้านอาหาร")

if st.button("เพิ่มข้อมูลร้านอาหาร"):
    if new_restaurant.strip():
        st.success("เพิ่มร้านอาหารเรียบร้อยแล้ว")
    else:
        st.error("กรุณากรอกชื่อร้านอาหาร")

st.caption("RESTAURANT BOOKING SYSTEM")
