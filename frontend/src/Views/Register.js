import React, { useState } from 'react'
import { Link } from 'react-router-dom';
import { setUserSession } from '../Components/Common/Auth/Sessions'
import axios from 'axios';
import { useToasts } from 'react-toast-notifications';
import addNotification from 'react-push-notification';

const Register = () => {

    const [username, setUsername] = useState('')
    const [password, setPassword] = useState('')
    const [password2, setPassword2] = useState('')
    const [email, setEmail] = useState('email@example.com')
    const [load, setLoad] = useState(false)
    const { addToast } = useToasts()

    const handleRegisterSubmit = (ev) => {
        ev.preventDefault()
        if (username === "" || password === "" || password2 === "" || email === "") alert("Remplissez tous les champs!")
        else if (password !== password2) alert("Les mots de passe ne correspondent pas!")
        else {
            setLoad(true)
            const body = JSON.stringify({ username, email, password });
            const config = { headers: { 'Content-Type': 'application/json' } }
            axios.post('http://localhost:8000/api/auth/register', body, config)
                .then(res => {
                    setUserSession(res.data.token, res.data.user, res.data.profile);       // REG OK   
                    addNotification({
                        title: 'Warning',
                        subtitle: 'QuizaPay!',
                        message: "Bienvenue " + res.data.user.username,
                        theme: 'darkblue',
                        native: true // when using native, your OS will handle theming.
                    })
                    addToast("Bienvenue" + res.data.user.username, {appearance: 'success', autoDismiss: true})
                    setLoad(false)
                    window.location.reload()                         // how to redirect paremmin?
                })
                .catch(err => {
                    setLoad(false)
                    addToast("Erreur!\n" + Object.values(err.response.data).flat(), {appearance: 'error', autoDismiss: true})
                })
        }
    }
    const handleInputChange = (ev) => {

        if (ev.target.name === 'username') setUsername(ev.target.value)
        else if (ev.target.name === 'password') setPassword(ev.target.value)
        else if (ev.target.name === 'password2') setPassword2(ev.target.value)
        else if (ev.target.name === 'email') setEmail(ev.target.value)
    }
    return (
        <>
            {/* <!--============= Hero Section Starts Here =============--> */}
            <div className="hero-section">
                {/* <div className="container">
                    <ul className="breadcrumb">
                        <li>
                            <Link to="index.html">Home</Link>
                        </li>
                        <li>
                            <Link to="/">Pages</Link>
                        </li>
                        <li>
                            <span>S'inscrire</span>
                        </li>
                    </ul>
                </div> */}
                <div className="bg_img hero-bg bottom_center" style={{backgroundImage: "url(" + "http://188.225.18.145/assets/images/banner/hero-bg.png" + ")"}}></div>
            </div>
            {/* <!--============= Hero Section Ends Here =============--> */}


            {/* <!--============= Account Section Starts Here =============--> */}
            <section className="account-section padding-bottom">
                <div className="container">
                    <div className="account-wrapper mt--100 mt-lg--440">
                        <div className="left-side">
                            <div className="section-header">
                                <h2 className="title">S'INSCRIRE</h2>
                                <p>Nous sommes heureux que tu sois là!</p>
                            </div>
                            <ul className="login-with">
                                <li>
                                    <Link to="/"><i className="fab fa-facebook"></i>Connectez-vous avec Facebook</Link>
                                </li>
                                <li>
                                    <Link to="/"><i className="fab fa-google-plus"></i>Connectez-vous avec Google</Link>
                                </li>
                            </ul>
                            <div className="or">
                                <span>Ou alors</span>
                            </div>
                            <form className="login-form" onSubmit={handleRegisterSubmit}>
                                <div className="form-group mb-30">
                                    <label htmlFor="login-user"><i className="far fa-user"></i></label>
                                    <input type="text" name="username" onChange={handleInputChange} value={username} placeholder="Entrez un nom d'utilisateur"/>
                                </div>
                                <div className="form-group mb-30">
                                    <label htmlFor="login-pass"><i className="fas fa-lock"></i></label>
                                    <input type="password" name="password" onChange={handleInputChange} value={password} placeholder="Entrer un mot de passe" />
                                    <span className="pass-type"><i className="fas fa-eye"></i></span>
                                </div>
                                <div className="form-group mb-30">
                                    <label htmlFor="login-pass2"><i className="fas fa-lock"></i></label>
                                    <input type="password" name="password2" onChange={handleInputChange} value={password2} placeholder="Confirmer le mot de passe" />
                                    <span className="pass-type"><i className="fas fa-eye"></i></span>
                                </div>
                                <div className="form-group checkgroup mb-30">
                                    <input type="checkbox" name="terms" id="check" /><label htmlFor="check" style={{left:22}}>Les termes et conditions d'utilisation</label>
                                </div>
                                <div className="form-group mb-0">
                                    <button type="submit" disabled={load} className="custom-button">S'INSCRIRE</button>
                                </div>
                            </form>
                        </div>
                        <div className="right-side cl-white">
                            <div className="section-header mb-0">
                                <h3 className="title mt-0">VOUS AVEZ DÉJÀ UN COMPTE?</h3>
                                <p>Connectez-vous et allez sur votre tableau de bord.</p>
                                <Link to="/login" disabled={load} className="custom-button transparent">Connecter</Link>
                            </div>
                        </div>
                    </div>
                </div>
            </section>
            {/* <!--============= Account Section Ends Here =============--> */}
        </>
    )
}
export default Register