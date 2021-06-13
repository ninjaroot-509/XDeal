import React, { useState } from 'react'
import { Link } from 'react-router-dom';
import { setUserSession } from '../Components/Common/Auth/Sessions'
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';
import addNotification from 'react-push-notification';

const Login = () => {

    const [username, setUsername] = useState('')
    const [password, setPassword] = useState('')
    const [load, setLoad] = useState(false)
    const { addToast } = useToasts()

    const handleLoginSubmit = (ev) => {
        ev.preventDefault();

        if (username && password) {
            setLoad(true)
            const config = { headers: { 'Content-Type': 'application/json' } }
            const body = JSON.stringify({ username, password })
            axios.post( 'http://localhost:8000/api/auth/login', body, config)
            .then(res => { 
                setUserSession(res.data.token, res.data.user, res.data.profile);       // LOGIN OK redirect 
                addNotification({
                    title: 'Warning',
                    subtitle: 'QuizaPay!',
                    message: "Bienvenue " + '' + res.data.user.username,
                    theme: 'darkblue',
                    native: true // when using native, your OS will handle theming.
                })
                addToast("Bienvenue " + '' + res.data.user.username, {appearance: 'success', autoDismiss: true})
                window.location.reload()
                setLoad(false)
                })
                .catch(err => {
                    setLoad(false)
                    addToast("Erreur! Nom d'utilisateur ou mot de passe invalide.", {appearance: 'error', autoDismiss: true})
                })
        } else {
            addToast("Nom d'utilisateur ou mot de passe manquant!", {appearance: 'warning', autoDismiss: true})
        }
    }
    const handleInputChange = (ev) => {
        if (ev.target.name === 'username') setUsername(ev.target.value)
        else if (ev.target.name === 'password') setPassword(ev.target.value)
    }
    return (
        <>
            {/* <!--============= Hero Section Starts Here =============--> */}
            <div className="hero-section">
                {/* <div className="container">
                    <ul className="breadcrumb">
                        <li>
                            <Link to="/">Home</Link>
                        </li>
                        <li>
                            <Link to="/">Pages</Link>
                        </li>
                        <li>
                            <span>S'identifier</span>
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
                                <h2 className="title">Hello, Bienvenue!</h2>
                                <p>Vous pouvez vous connecter à votre compte Dealx ici.</p>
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
                            <form className="login-form" onSubmit={handleLoginSubmit}>
                                <div className="form-group mb-30">
                                    <label htmlFor="login-email"><i className="far fa-user"></i></label>
                                    <input type="text" name="username" onChange={handleInputChange} value={username} placeholder="Entrez votre nom d'utilisateur"/>
                                </div>
                                <div className="form-group">
                                    <label htmlFor="login-pass"><i className="fas fa-lock"></i></label>
                                    <input type="password" name="password" onChange={handleInputChange} value={password} placeholder="Entrez votre Mot de passe"/>
                                    <span className="pass-type"><i className="fas fa-eye"></i></span>
                                </div>
                                <div className="form-group">
                                    <Link to="/">Mot de passe oublié?</Link>
                                </div>
                                <div className="form-group mb-0">
                                    <button type="submit" className="custom-button" disabled={load}>CONNECTER</button>
                                </div>
                            </form>
                        </div>
                        <div className="right-side cl-white">
                            <div className="section-header mb-0">
                                <h3 className="title mt-0">NOUVEAU ICI?</h3>
                                <p>Inscrivez-vous et créez votre compte</p>
                                <Link to="/register" disabled={load} className="custom-button transparent">S'inscrire</Link>
                            </div>
                        </div>
                    </div>
                </div>
            </section>
            {/* <!--============= Account Section Ends Here =============--> */}
        </>
    )
}
export default Login