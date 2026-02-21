## OOP
class Mobile:
    def __init__(self, owner, brand, model, color, camera_number, have_flash) -> None:
        self.owner = owner
        self.brand = brand
        self.model = model
        self.color = color
        self.camera_number = camera_number
        self.have_flash = have_flash
        self.telegram = False

    def call(self, number):
        print(f'Calling {number} ...')

    def install_telegram(self):
        self.telegram = True

    def send_telegram_message(self, message):
        if self.telegram:
            print(f'{self} Message sended: {message}')
        else:
            raise NotImplementedError('Telegram is not installed')


    def __str__(self) -> str:
        return f'<{self.owner}\'s {self.brand}-{self.model} {self.color}>'



mobile_mohammad = Mobile('Mohammad', 'Samsung', 'S23', 'black', 3, True)
mobile_zahra = Mobile('Zahra', 'Samsung', 'S23', 'silver', 3, True)

mobile_mohammad.install_telegram()
mobile_mohammad.send_telegram_message('Salam')

mobile_zahra.install_telegram()
mobile_zahra.send_telegram_message('Salam')

