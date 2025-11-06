import reflex as rx
from lyeProject.studio.main import index
from lyeProject.studio.gallery import gallery   # ✅ 같이 등록

app = rx.App()
app.add_page(index, route="/")
app.add_page(gallery, route="/gallery")
