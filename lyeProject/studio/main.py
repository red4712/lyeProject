import reflex as rx
from lyeProject.studio.gallery import gallery

def index() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.text("🎬 SceneFrame", font_size="36px", font_weight="700"),
            rx.text("나만의 단편 영화 갤러리", font_size="20px", color="#888"),
            rx.button(
                "ENTER",
                bg="#1E88E5",
                color="white",
                padding="12px 24px",
                border_radius="10px",
                on_click=rx.redirect("/gallery"),  # ✅ 버튼 클릭 시 이동
            ),
            spacing="5",
        ),
        min_height="100vh",
        background="#0D0D0D",
    )
