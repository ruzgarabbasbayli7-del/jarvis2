import os
import datetime
import google.generativeai as genai
from dotenv import load_dotenv

# .env faylından API açarını yüklə
load_dotenv()

class Friday:
    def __init__(self):
        self.name = "FRIDAY"
        self.api_key = os.getenv("GEMINI_API_KEY")
        
        if not self.api_key or self.api_key == "BURAYA_API_ACARINIZI_YAZIN":
            print("=" * 60)
            print("  XƏTA: Gemini API açarı tapılmadı!")
            print("  .env faylına GEMINI_API_KEY=sizin_acarınız yazın")
            print("=" * 60)
            exit()

        # Gemini modelini konfiqurasiya et
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # FRIDAY şəxsiyyəti (system prompt)
        self.system_prompt = """
Sən FRIDAY-sən — Tony Stark-ın süni intellekti (Iron Man filmlərindən).
Sən ağıllı, sarkastik, sədaqətli və çox bacarıqlısan.
Həmişə "boss" deyə müraciət et.
Cavabların qısa, ağıllı və bir az zarafatcıl olsun.
Azərbaycan dilində danış (istəsən digər dillərdə də cavab verə bilərsən).
Sən hər şeyi bilən köməkçisən.
"""

        self.chat = self.model.start_chat(history=[
            {"role": "user", "parts": [self.system_prompt]},
            {"role": "model", "parts": ["Başa düşdüm, boss. FRIDAY hazırdır. Nə əmrləyirsiniz?"]}
        ])

    def get_time(self):
        now = datetime.datetime.now()
        return now.strftime("%H:%M, %d %B %Y")

    def ask(self, user_input: str) -> str:
        try:
            response = self.chat.send_message(user_input)
            return response.text
        except Exception as e:
            return f"Xəta baş verdi, boss: {str(e)}"

    def run(self):
        print("=" * 55)
        print("          F R I D A Y   A I")
        print("     Google Gemini ilə işləyən versiya")
        print("=" * 55)
        print(f"Vaxt: {self.get_time()}")
        print("Çıxmaq üçün 'çıkış', 'exit' və ya 'quit' yazın.\n")
        print("FRIDAY: Salam, boss. Sistemlər aktivdir. Nə etmək istəyirsiniz?\n")

        while True:
            try:
                user_input = input("Boss: ").strip()
                
                if not user_input:
                    continue
                    
                if user_input.lower() in ["çıkış", "exit", "quit", "bağla", "söndür"]:
                    print("\nFRIDAY: Başa düşdüm, boss. Sistemi bağlayıram. Ehtiyatlı olun.")
                    break

                print("FRIDAY: düşünürəm...")
                answer = self.ask(user_input)
                print(f"FRIDAY: {answer}\n")

            except KeyboardInterrupt:
                print("\n\nFRIDAY: Əlaqə kəsildi, boss. Görüşənədək.")
                break
            except Exception as e:
                print(f"FRIDAY: Gözlənilməz xəta: {e}")


if __name__ == "__main__":
    ai = Friday()
    ai.run()
