@main.route('/event/<int:event_id>/register', methods=['POST'])
@login_required
@role_required(['Student'])
def register_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    # 1. Check Deadline
    if datetime.utcnow() > event.deadline:
        flash('Registration deadline has passed.', 'danger')
        return redirect(url_for('main.event_details', id=event_id))
    
    # 2. Check Capacity
    current_regs = Registration.query.filter_by(event_id=event_id).count()
    if current_regs >= event.max_capacity:
        flash('Event is full.', 'danger')
        return redirect(url_for('main.event_details', id=event_id))
    
    # 3. Check Duplicate
    existing = Registration.query.filter_by(event_id=event_id, student_id=current_user.id).first()
    if existing:
        flash('You are already registered.', 'warning')
        return redirect(url_for('main.event_details', id=event_id))

    new_reg = Registration(event_id=event_id, student_id=current_user.id)
    db.session.add(new_reg)
    db.session.commit()
    
    # Create Notification (Helper function logic)
    send_notification(current_user.id, f"Successfully registered for {event.name}")
    
    flash('Registration successful!', 'success')
    return redirect(url_for('main.student_dashboard'))