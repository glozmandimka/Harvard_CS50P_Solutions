from fpdf import FPDF, Align


def main():
    user_name = input("Name: ")
    make_shirt(user_name)


def make_shirt(name):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(False)
    # Print title
    pdf.set_font("Times", size=35)
    pdf.cell(80)
    pdf.cell(30, 30, "CS50 Shirtificate", align="C")
    # Insert photo
    pdf.image('shirtificate.png', w=190, x=Align.C, y=60)
    # Write name on the shirt
    pdf.set_y(120)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Times", size=36)
    pdf.cell(text=f"{name} took CS50", center=True, )
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
