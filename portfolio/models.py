from django.db import models


class Offers(models.Model):
    company_name = models.CharField(max_length = 100, verbose_name = 'Компания') # Наименование компании
    vacancy = models.CharField(max_length = 100, verbose_name = 'Вакансия') # Наименование вакансии
    link_vacancy = models.CharField(max_length = 100, verbose_name = 'Ссылка на вакансию' ) # ссылка на вакансию
    phone_number = models.CharField(max_length = 100, verbose_name = 'Телефон') # Номер телефона hr
    email = models.EmailField(verbose_name='Email') ; # Email компании
    message = models.TextField(verbose_name='Сообщение') # Сообщение компании
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки") # Дата заявки
    
    
    def __str__(self):
        return f"Оффер от {self.company_name}"
    
    class Meta:
        verbose_name = "Входящий оффер"
        verbose_name_plural = "Входящие офферы"

        