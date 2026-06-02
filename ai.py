from datetime import datetime
import random

def generate_post():
    """
    Generate daily Instagram post content from templates.
    Returns: caption with hashtags
    """
    templates = [
        "🌟 Every day is a new opportunity to grow! ✨\nDon't wait for the perfect moment, create it now.\n#inspiration #productivity #lifestyle #motivation #success #dailypost",
        "💪 Your goals are waiting for you! Let's make it happen today.\n🚀 The best time to start is now!\n#motivation #goals #hustle #entrepreneurship #mindset #success",
        "✨ Small steps lead to big results. Keep pushing! 🎯\nConsistency is the key to success.\n#grind #progress #success #entrepreneur #lifestyle #dailywin",
        "🎯 Focus on what you can control and let go of the rest.\n💎 You've got this!\n#mindfulness #focus #motivation #success #personalgrowth #inspiration",
        "🌈 Be the energy you want to attract! ✨\nPositivity breeds success.\n#positivevibes #energy #motivation #success #mindset #grateful"
    ]
    
    return random.choice(templates)

def generate_post_with_image_prompt():
    """
    Generate post content AND image prompt for DALL-E or similar
    """
    prompt = """Eres un experto en marketing de Instagram y content creation.
Crea un post diario viral.

Devuelve:
1. Caption para Instagram (máx 2-3 frases con emojis)
2. Descripción de imagen (para usar con DALL-E) - una línea clara y visual

Temática: inspiración, productividad o lifestyle moderno

Formato de respuesta:
[CAPTION]
Tu caption aquí
[IMAGE_PROMPT]
Descripción visual detallada para generar imagen"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8,
        max_tokens=400
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    print("Testing AI content generation...")
    content = generate_post()
    print("\nGenerated content:")
    print(content)
