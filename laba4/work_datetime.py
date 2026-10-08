def show_today():
    from datetime import datetime
    return f"Сьогодні: {datetime.now().strftime('%d.%m.%Y %H:%M')}"