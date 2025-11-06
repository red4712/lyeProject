import reflex as rx
from lyeProject.studio.db import get_connection


# ✅ DB에서 갤러리 데이터 가져오기
def fetch_gallery_data():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM gallery_items ORDER BY id DESC")
            rows = cursor.fetchall()
            return rows
    finally:
        conn.close()


# ✅ 갤러리 페이지
def gallery() -> rx.Component:
    data = fetch_gallery_data() or []  # 데이터 없을 경우 안전하게 처리

    return rx.center(
        rx.vstack(
            # 제목
            rx.text("🎞 Scene Gallery", font_size="32px", font_weight="700"),
            rx.text("DB에서 불러온 블렌더 장면 리스트", color="#999", font_size="18px"),

            # 카드 리스트
            rx.flex(
                *[
                    rx.card(
                        rx.vstack(
                            rx.image(
                                src=item.get("image_path", "/images/default.png"),
                                width="300px",
                                height="200px",
                                border_radius="12px",
                                object_fit="cover",
                            ),
                            rx.text(item.get("title", "제목 없음"), font_weight="600", font_size="18px"),
                            rx.text(item.get("description", "내용 없음"), color="#ccc", font_size="14px"),
                            rx.text(f"🎵 {item.get('music', '-')}", color="#aaa", font_size="12px"),
                            rx.text(f"💬 {item.get('dialogue', '-')}", color="#888", font_size="12px"),
                            spacing="2",
                            align="start",
                        ),
                        width="320px",
                        height="360px",
                        padding="14px",
                        background="#1a1a1a",
                        border_radius="12px",
                        box_shadow="0 0 8px rgba(255,255,255,0.1)",
                    )
                    for item in data
                ],
                flex_wrap="wrap",
                justify="center",
                gap="24px",
                width="100%",
                padding_top="20px",
            ),

            # 뒤로가기 버튼
            rx.button("BACK", bg="#444", color="white", on_click=rx.redirect("/")),
            spacing="5",
        ),
        min_height="100vh",
        background="#0D0D0D",
        color="white",
        padding="20px",
    )
