def actions(request):
    raw = request.session.get('actions', [])
    grouped = {}
    for text in raw:
        if 'created' in text and ':' in text:
            after = text.split('created')[-1].strip()
            model, name = after.split(':', 1)
            grouped.setdefault(model.strip(), []).append(name.strip())
    return {'actions_grouped': grouped}



