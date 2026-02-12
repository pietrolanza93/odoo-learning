{
    'name': 'Contatti Progettisti',        # Il nome che vedrai nell'elenco delle App
    'version': '1.0',                     # La versione del tuo modulo
    'category': 'Tools',                  # La categoria (puoi mettere quello che vuoi)
    'summary': 'Aggiunge campi per i progettisti nei contatti',
    
    # moduli che devono essere già installati
    'depends': ['base', 'contacts'], 
    
    # file XML che definiscono l'interfaccia grafica
    'data': [
        'views/progettista.xml',
    ],
    
    'installable': True,                  # Permette di installare il modulo
    'application': True,                  # Lo fa apparire nella lista principale delle App
}